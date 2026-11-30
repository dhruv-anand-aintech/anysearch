"""Seltz (seltz.ai) — agent-oriented web search with base/pro tiers and vertical scopes."""

from __future__ import annotations

from typing import Any, Dict, List, Optional

import httpx

from .._http import PreparedRequest
from ..types import SearchRequest, SearchResponse
from .base import BaseProvider, Capability

# Seltz exposes two ranking tiers; there is no third "deep research" search tier
# (the separate Agent API is not part of the unified search surface).
_TIER = {"fast": "base", "balanced": "pro", "deep": "pro"}
_ANSWER_MODEL = {"fast": "seltz-base", "balanced": "seltz-pro", "deep": "seltz-pro"}


def _title_from_properties(properties: Any) -> Optional[str]:
    if not isinstance(properties, dict):
        return None
    for key in ("title", "name"):
        value = properties.get(key)
        if isinstance(value, str) and value:
            return value
    company = properties.get("company")
    if isinstance(company, dict):
        name = company.get("name")
        if isinstance(name, str) and name:
            return name
    return None


def _snippet_texts(item: Dict[str, Any]) -> List[str]:
    texts: List[str] = []
    for snippet in item.get("snippets") or []:
        if isinstance(snippet, str):
            texts.append(snippet)
        elif isinstance(snippet, dict):
            text = snippet.get("text")
            if isinstance(text, str) and text:
                texts.append(text)
    return texts


def _answer_query(req: SearchRequest) -> str:
    """The answer endpoint has no domain filters; express them as query operators."""
    parts = [req.query]
    parts.extend(f"site:{domain}" for domain in req.include_domains)
    parts.extend(f"-site:{domain}" for domain in req.exclude_domains)
    return " ".join(part for part in parts if part).strip()


class SeltzProvider(BaseProvider):
    name = "seltz"
    aliases = ("seltz_ai",)
    env_keys = ("SELTZ_API_KEY",)
    base_url_env = ("SELTZ_BASE_URL",)
    default_base_url = "https://api.seltz.ai"
    extra_package = "seltz"
    native_client = ("seltz", ("Seltz",))
    capabilities = frozenset(
        {
            Capability.DOMAINS,
            Capability.DATE,
            Capability.MODE,
            Capability.ANSWER,
            Capability.CONTENT,
            Capability.HIGHLIGHTS,
            Capability.NEWS,
        }
    )

    def prepare(self, req: SearchRequest) -> PreparedRequest:
        if req.answer:
            body: Dict[str, Any] = {
                "query": _answer_query(req),
                "include_content": req.include_content,
            }
            if req.mode:
                body["model"] = _ANSWER_MODEL[req.mode]
            if req.search_type == "news":
                body["scope"] = "news"
        else:
            body = {
                "query": req.query,
                "max_results": req.max_results,
                # `snippets` is opt-in, so ask for it explicitly when highlights or
                # the short description are wanted.
                "fields": {"content": req.include_content, "snippets": True},
            }
            if req.include_domains:
                body["include_domains"] = req.include_domains
            if req.exclude_domains:
                body["exclude_domains"] = req.exclude_domains
            if req.start_published_date:
                body["from_date"] = req.start_published_date
            if req.end_published_date:
                body["to_date"] = req.end_published_date
            if req.mode:
                body["tier"] = _TIER[req.mode]
            if req.search_type == "news":
                body["scope"] = "news"
        body.update(req.extra)
        endpoint = "/v1/answer" if req.answer else "/v1/search"
        return PreparedRequest(
            method="POST",
            url=f"{self.base_url}{endpoint}",
            headers={"x-api-key": self.api_key or "", "Content-Type": "application/json"},
            json=body,
        )

    def parse(self, response: httpx.Response, req: SearchRequest, elapsed_ms: float) -> SearchResponse:
        data = response.json()
        if req.answer:
            results = []
            for citation in data.get("citations") or []:
                if not isinstance(citation, dict):
                    continue
                results.append(
                    self._result(
                        url=citation.get("url"),
                        text=citation.get("content") if req.include_content else None,
                        raw=citation,
                    )
                )
            return self._response(
                req,
                results,
                data,
                answer=data.get("answer"),
                request_id=data.get("request_id"),
                elapsed_ms=elapsed_ms,
            )

        results = []
        for item in data.get("documents") or []:
            texts = _snippet_texts(item)
            results.append(
                self._result(
                    title=_title_from_properties(item.get("properties")),
                    url=item.get("url"),
                    snippet=texts[0] if texts else None,
                    text=item.get("content") if req.include_content else None,
                    highlights=texts if req.highlights else [],
                    published_date=item.get("published_date"),
                    raw=item,
                )
            )
        return self._response(
            req,
            results,
            data,
            request_id=data.get("request_id"),
            elapsed_ms=elapsed_ms,
        )
