import type { HttpResponse } from "../http.js";
import type { SearchRequest, SearchResponse } from "../types.js";
import { finalize, result, type ProviderContext, type ProviderSpec } from "./base.js";

// Seltz exposes two ranking tiers; there is no third "deep research" search tier
// (the separate Agent API is not part of the unified search surface).
const TIER: Record<string, string> = { fast: "base", balanced: "pro", deep: "pro" };
const ANSWER_MODEL: Record<string, string> = {
  fast: "seltz-base",
  balanced: "seltz-pro",
  deep: "seltz-pro",
};

function titleFromProperties(properties: unknown): string | undefined {
  if (!properties || typeof properties !== "object") return undefined;
  const props = properties as Record<string, unknown>;
  for (const key of ["title", "name"]) {
    const value = props[key];
    if (typeof value === "string" && value) return value;
  }
  const company = props.company;
  if (company && typeof company === "object") {
    const name = (company as Record<string, unknown>).name;
    if (typeof name === "string" && name) return name;
  }
  return undefined;
}

function snippetTexts(item: any): string[] {
  const snippets = Array.isArray(item?.snippets) ? item.snippets : [];
  const texts: string[] = [];
  for (const snippet of snippets) {
    if (typeof snippet === "string" && snippet) texts.push(snippet);
    else if (snippet && typeof snippet.text === "string" && snippet.text) texts.push(snippet.text);
  }
  return texts;
}

/** The answer endpoint has no domain filters; express them as query operators. */
function answerQuery(req: SearchRequest): string {
  const parts = [req.query];
  for (const domain of req.includeDomains) parts.push(`site:${domain}`);
  for (const domain of req.excludeDomains) parts.push(`-site:${domain}`);
  return parts.filter(Boolean).join(" ").trim();
}

export const seltz: ProviderSpec = {
  name: "seltz",
  aliases: ["seltz_ai"],
  envKeys: ["SELTZ_API_KEY"],
  baseUrlEnv: ["SELTZ_BASE_URL"],
  defaultBaseUrl: "https://api.seltz.ai",
  extraPackage: "seltz",
  nativeImport: { module: "seltz", exports: ["Seltz", "default"] },
  capabilities: new Set(["domains", "date", "mode", "answer", "content", "highlights", "news"]),

  prepare(ctx: ProviderContext, req: SearchRequest) {
    let body: Record<string, unknown>;
    if (req.answer) {
      body = { query: answerQuery(req), include_content: req.includeContent };
      if (req.mode) body.model = ANSWER_MODEL[req.mode];
      if (req.searchType === "news") body.scope = "news";
    } else {
      body = {
        query: req.query,
        max_results: req.maxResults,
        // `snippets` is opt-in, so ask for it explicitly when highlights or
        // the short description are wanted.
        fields: { content: req.includeContent, snippets: true },
      };
      if (req.includeDomains.length) body.include_domains = req.includeDomains;
      if (req.excludeDomains.length) body.exclude_domains = req.excludeDomains;
      if (req.startPublishedDate) body.from_date = req.startPublishedDate;
      if (req.endPublishedDate) body.to_date = req.endPublishedDate;
      if (req.mode) body.tier = TIER[req.mode];
      if (req.searchType === "news") body.scope = "news";
    }
    Object.assign(body, req.extra);
    return {
      method: "POST",
      url: `${ctx.baseUrl}${req.answer ? "/v1/answer" : "/v1/search"}`,
      headers: { "x-api-key": ctx.apiKey ?? "", "Content-Type": "application/json" },
      json: body,
    };
  },

  parse(_ctx, res: HttpResponse, req: SearchRequest, elapsedMs: number): SearchResponse {
    const data = res.data ?? {};
    if (req.answer) {
      const results = (Array.isArray(data.citations) ? data.citations : []).map((citation: any) =>
        result({
          url: citation?.url,
          text: req.includeContent ? citation?.content : undefined,
          raw: citation,
        }),
      );
      return finalize(seltz, req, results, data, {
        answer: data.answer,
        requestId: data.request_id,
        elapsedMs,
      });
    }

    const results = (Array.isArray(data.documents) ? data.documents : []).map((item: any) => {
      const texts = snippetTexts(item);
      return result({
        title: titleFromProperties(item?.properties),
        url: item?.url,
        snippet: texts[0],
        text: req.includeContent ? item?.content : undefined,
        highlights: req.highlights ? texts : [],
        publishedDate: item?.published_date,
        raw: item,
      });
    });
    return finalize(seltz, req, results, data, {
      requestId: data.request_id,
      elapsedMs,
    });
  },
};
