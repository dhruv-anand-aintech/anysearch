"""Official docs-backed metadata for the search capability matrix.

All `source_url` values must point at provider documentation (never the anysearch repo).
"""

from __future__ import annotations

# Primary docs + website per slug (overrides generator defaults where set).
LINKS: dict[str, dict[str, str]] = {
    "octen": {
        "docs": "https://docs.octen.ai/api-reference/search",
        "website": "https://octen.ai",
    },
    "exa": {"docs": "https://exa.ai/docs/reference/search", "website": "https://exa.ai"},
    "parallel": {
        "docs": "https://docs.parallel.ai/search/modes",
        "website": "https://parallel.ai",
    },
    "tavily": {
        "docs": "https://docs.tavily.com/documentation/api-reference/endpoint/search",
        "website": "https://tavily.com",
    },
    "brave": {
        "docs": "https://api-dashboard.search.brave.com/app/documentation/web-search/get-started",
        "website": "https://brave.com/search/api/",
    },
    "keiro": {
        "docs": "https://keirolabs.cloud/",
        "website": "https://keirolabs.cloud",
    },
    "seltz": {
        "docs": "https://docs.seltz.ai/api-reference/search",
        "website": "https://seltz.ai",
    },
    "linkup": {
        "docs": "https://docs.linkup.so/pages/documentation/endpoints/search/overview",
        "website": "https://www.linkup.so",
    },
    "perplexity": {
        "docs": "https://docs.perplexity.ai/api-reference/search-post",
        "website": "https://www.perplexity.ai",
    },
    "gemini": {
        "docs": "https://ai.google.dev/gemini-api/docs/google-search",
        "website": "https://ai.google.dev/gemini-api",
    },
    "serper": {"docs": "https://serper.dev/docs", "website": "https://serper.dev"},
    "serpapi": {"docs": "https://serpapi.com/search-api", "website": "https://serpapi.com"},
    "searchapi": {
        "docs": "https://www.searchapi.io/docs/google",
        "website": "https://www.searchapi.io",
    },
    "you": {
        "docs": "https://you.com/docs/search/overview",
        "website": "https://you.com",
    },
    "jina": {"docs": "https://jina.ai/reader/", "website": "https://jina.ai"},
    "kagi": {
        "docs": "https://help.kagi.com/kagi/api/search.html",
        "website": "https://kagi.com",
    },
    "firecrawl": {
        "docs": "https://docs.firecrawl.dev/api-reference/endpoint/search",
        "website": "https://www.firecrawl.dev",
    },
    "google_pse": {
        "docs": "https://developers.google.com/custom-search/v1/reference/rest/v1/cse/list",
        "website": "https://programmablesearchengine.google.com",
    },
    "searxng": {
        "docs": "https://docs.searxng.org/dev/search_api.html",
        "website": "https://docs.searxng.org",
    },
    "duckduckgo": {
        "docs": "https://pypi.org/project/ddgs/",
        "website": "https://duckduckgo.com",
    },
    "keenable": {
        "docs": "https://docs.keenable.ai/api-reference/search",
        "website": "https://keenable.ai",
    },
    "tinyfish": {
        "docs": "https://docs.tinyfish.ai/search-api/reference",
        "website": "https://www.tinyfish.ai",
    },
    "deepseek": {
        "docs": "https://api-docs.deepseek.com/guides/search/",
        "website": "https://www.deepseek.com",
    },
    "brightdata": {
        "docs": "https://docs.brightdata.com/scraping-automation/serp-api/introduction",
        "website": "https://brightdata.com",
    },
    "dataforseo": {
        "docs": "https://docs.dataforseo.com/v3/serp/google/organic/live/advanced/",
        "website": "https://dataforseo.com",
    },
    "openai": {
        "docs": "https://platform.openai.com/docs/guides/tools-web-search",
        "website": "https://openai.com",
    },
    "anthropic": {
        "docs": "https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool",
        "website": "https://www.anthropic.com",
    },
    "xai": {
        "docs": "https://docs.x.ai/docs/guides/live-search",
        "website": "https://x.ai",
    },
}

# PyPI or provider install docs for optional native SDK extras (never anysearch repo).
EXTRA_SOURCES: dict[str, str] = {
    "octen": "https://pypi.org/project/octen/",
    "exa": "https://pypi.org/project/exa-py/",
    "parallel": "https://pypi.org/project/parallel-web/",
    "tavily": "https://pypi.org/project/tavily-python/",
    "keiro": "https://pypi.org/project/keirolabs/",
    "seltz": "https://pypi.org/project/seltz/",
    "linkup": "https://docs.linkup.so/pages/sdk/python/python",
    "perplexity": "https://pypi.org/project/perplexityai/",
    "gemini": "https://pypi.org/project/google-genai/",
    "serpapi": "https://pypi.org/project/google-search-results/",
    "firecrawl": "https://pypi.org/project/firecrawl-py/",
    "duckduckgo": "https://pypi.org/project/ddgs/",
}

# Env var documentation (authentication / configuration).
ENV_SOURCES: dict[str, str] = {
    "octen": "https://docs.octen.ai/overview/quickstart",
    "exa": "https://exa.ai/docs/reference/quickstart",
    "parallel": "https://docs.parallel.ai/getting-started/overview",
    "tavily": "https://docs.tavily.com/documentation/api-reference/endpoint/search",
    "brave": "https://api-dashboard.search.brave.com/app/documentation/web-search/get-started",
    "keiro": "https://keirolabs.cloud/",
    "seltz": "https://docs.seltz.ai/quickstart",
    "linkup": "https://docs.linkup.so/pages/documentation/endpoints/search/reference",
    "perplexity": "https://docs.perplexity.ai/docs/search/quickstart",
    "gemini": "https://ai.google.dev/gemini-api/docs/api-key",
    "serper": "https://serper.dev/docs",
    "serpapi": "https://serpapi.com/search-api",
    "searchapi": "https://www.searchapi.io/docs/google",
    "you": "https://you.com/docs/api-reference/search/v1-search",
    "jina": "https://jina.ai/reader/",
    "kagi": "https://help.kagi.com/kagi/api/search.html",
    "firecrawl": "https://docs.firecrawl.dev/api-reference/endpoint/search",
    "google_pse": "https://developers.google.com/custom-search/v1/using_rest",
    "searxng": "https://docs.searxng.org/admin/settings/settings_search/",
    "duckduckgo": "https://pypi.org/project/ddgs/",
    "keenable": "https://docs.keenable.ai/authentication",
    "tinyfish": "https://docs.tinyfish.ai/search-api/reference",
    "deepseek": "https://api-docs.deepseek.com/guides/search/",
    "brightdata": "https://docs.brightdata.com/api-reference/authentication",
    "dataforseo": "https://docs.dataforseo.com/v3/auth/",
    "openai": "https://platform.openai.com/docs/guides/tools-web-search",
    "anthropic": "https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool",
    "xai": "https://docs.x.ai/docs/guides/live-search",
}

MODE_META: dict[str, dict] = {
    "octen": {
        "values": ["balanced"],
        "source": "https://docs.octen.ai/api-reference/search",
        "comment": (
            "POST `/search` exposes one Web Search tier. Octen's separate Broad Search and "
            "Deep Research endpoints are not mapped to the unified `mode` parameter."
        ),
    },
    "exa": {
        "values": ["fast", "balanced", "deep"],
        "source": "https://exa.ai/docs/reference/search-api-guide",
        "comment": (
            "POST /search `type`: `instant`/`fast` (latency), `auto` (balanced), `deep` / "
            "`deep-lite` / `deep-reasoning` (agentic multi-source synthesis; optional `output_schema`). "
            "anysearch: fast→fast, balanced→auto, deep→deep."
        ),
    },
    "tavily": {
        "values": ["fast", "balanced", "deep"],
        "source": "https://docs.tavily.com/documentation/best-practices/best-practices-search",
        "comment": (
            "**Search API** `search_depth`: `ultra-fast`/`fast`→fast, `basic`→balanced (`include_answer` "
            "is a short blurb, not deep research). **Research API** (`POST /research`) `model`: "
            "`mini`/`auto`→balanced, `pro`→deep (multi-agent cited report). Same `TAVILY_API_KEY`."
        ),
    },
    "parallel": {
        "values": ["fast", "balanced", "deep"],
        "source": "https://docs.parallel.ai/search/modes",
        "comment": (
            "**Search API** `mode`: `basic`→fast, `advanced`→balanced (richer retrieval, not synthesis). "
            "**Task API** (`POST /v1/tasks/runs`) `processor`: Lite/Base→fast, Core→balanced, "
            "Pro/Ultra→deep (structured output with citations). Same `PARALLEL_API_KEY`."
        ),
    },
    "linkup": {
        "values": ["fast", "balanced", "deep"],
        "source": "https://docs.linkup.so/pages/documentation/endpoints/search/overview",
        "comment": (
            "Native `depth`: `fast`, `standard` (balanced), or `deep` (multi-iteration agentic "
            "search-and-scrape). Cited synthesis uses `outputType=sourcedAnswer` (`answer=true` in "
            "anysearch), including at `deep` depth. anysearch: fast/balanced/deep→matching depth."
        ),
    },
    "keiro": {
        "values": ["fast", "balanced", "deep"],
        "source": "https://keirolabs.cloud/",
        "comment": (
            "v2 Search `mode`: `light`→fast, `ai`→balanced, `deep`→deep. anysearch uses "
            "`/api/v2/search/flash` for fast mode, `/api/v2/keiro` by default, "
            "and `/api/v2/search/content` for full-text content."
        ),
    },
    "seltz": {
        "values": ["fast", "balanced"],
        "source": "https://docs.seltz.ai/pricing",
        "comment": (
            "Search `tier`: `base`→fast (first-stage ranking, >200 ms) and `pro`→balanced "
            "(one extra reranking stage, 200–500 ms, the default). Answer maps the same "
            "knob to `model` (`seltz-base` / `seltz-pro`). Seltz has no deeper search "
            "tier; its separate Agent API (`effort` low–max) is not mapped to `mode`."
        ),
    },
    "brave": {
        "values": ["balanced", "deep"],
        "source": "https://api-dashboard.search.brave.com/app/documentation/web-search",
        "comment": (
            "**Web/news SERP** (`/res/v1/web/search`) → matrix `balanced`. **Answers API** "
            "(`POST /res/v1/chat/completions`, `model=brave`) → balanced (single-pass grounded answer); "
            "`enable_research=true` (streaming)→deep. Same `BRAVE_API_KEY`."
        ),
    },
    "jina": {
        "values": ["balanced"],
        "source": "https://jina.ai/reader/",
        "comment": (
            "Reader Search has no vendor fast/synthesis mode knob. Default returns SERP + optional "
            "page markdown; `X-Respond-With: no-content` is a fetch shortcut, not a latency tier."
        ),
    },
    "perplexity": {
        "values": ["balanced", "deep"],
        "source": "https://docs.perplexity.ai/docs/search/quickstart",
        "comment": (
            "**Search API** (`POST /search`) → matrix `balanced`: raw ranked `results[]` (anysearch SDK). "
            "**Sonar** (`POST /chat/completions`) → model `sonar`→balanced (grounded answer + citations), "
            "`sonar-pro`→deep (multi-source research synthesis). Same `PERPLEXITY_API_KEY`."
        ),
    },
    "gemini": {
        "values": ["balanced"],
        "source": "https://ai.google.dev/gemini-api/docs/google-search",
        "comment": (
            "`generateContent` with `tools: [{google_search: {}}]` — model decides when to search "
            "and returns synthesized text plus `groundingMetadata` sources (use `answer=true` in anysearch). "
            "Default model `gemini-2.5-flash` via `provider_config.gemini.model`."
        ),
    },
    "firecrawl": {
        "values": ["balanced"],
        "source": "https://docs.firecrawl.dev/features/search",
        "comment": (
            "Single search tier (title, URL, description). `scrapeOptions` fetches page bodies "
            "but is not an AI synthesis `mode`."
        ),
    },
    "you": {
        "values": ["fast", "balanced", "deep"],
        "source": "https://you.com/docs/search/overview",
        "comment": (
            "**Search API** (`POST /v1/search`) → matrix `balanced` (ranked snippets, SDK). "
            "**Research API** (`POST /v1/research`) → `research_effort`: `lite`→fast, `standard`→balanced, "
            "`deep` / `exhaustive`→deep (cited synthesis). Same `YDC_API_KEY`."
        ),
    },
    "kagi": {
        "values": ["balanced"],
        "source": "https://help.kagi.com/kagi/api/search.html",
        "comment": (
            "No request `mode`; snippet length comes from account Settings → Search."
        ),
    },
    "serper": {
        "values": ["balanced"],
        "source": "https://serper.dev/docs",
        "comment": (
            "Google SERP proxy: one ranked result style per call (no fast/deep API knob). "
            "Matrix `balanced` = standard /search or /news endpoint."
        ),
    },
    "serpapi": {
        "values": ["balanced"],
        "source": "https://serpapi.com/search-api",
        "comment": (
            "Aggregated Google engine API: no latency/depth parameter on the search call. "
            "Matrix `balanced` = default engine JSON response."
        ),
    },
    "searchapi": {
        "values": ["balanced"],
        "source": "https://www.searchapi.io/docs/google",
        "comment": (
            "Google engine wrapper: single SERP depth per request (no native fast/deep tier)."
        ),
    },
    "google_pse": {
        "values": ["balanced"],
        "source": "https://developers.google.com/custom-search/v1/reference/rest/v1/cse/list",
        "comment": (
            "Custom Search JSON API: no search-depth or speed preset—only `num`, `sort`, "
            "and `siteSearch` filters. Matrix `balanced` = default `cse.list` behavior."
        ),
    },
    "searxng": {
        "values": ["balanced"],
        "source": "https://docs.searxng.org/dev/search_api.html",
        "comment": (
            "Meta-search JSON API: result richness depends on configured engines, not a "
            "global depth flag. Matrix `balanced` = default instance search."
        ),
    },
    "duckduckgo": {
        "values": ["balanced"],
        "source": "https://pypi.org/project/ddgs/",
        "comment": (
            "Keyless DDGS client: instant web results without a depth parameter. "
            "Matrix `balanced` = default `text()` search."
        ),
    },
    "keenable": {
        "values": ["fast", "balanced"],
        "source": "https://docs.keenable.ai/api-reference/search",
        "comment": (
            "`mode=realtime` maps to fast and `mode=pro` (the default) maps to balanced. "
            "There is no separate deep tier; anysearch maps deep to pro."
        ),
    },
    "tinyfish": {
        "values": [],
        "source": "https://docs.tinyfish.ai/search-api/reference",
        "comment": (
            "One Search endpoint with no named fast/balanced/deep tier. Result count is "
            "fixed per page and controlled by `domain_type`, dates and pagination."
        ),
    },
    "deepseek": {
        "values": [],
        "source": "https://api-docs.deepseek.com/guides/search/",
        "comment": (
            "Single raw Search endpoint. `count` and `need_content` configure the "
            "response, not a search-quality tier."
        ),
    },
    "brightdata": {
        "values": ["balanced"],
        "source": "https://docs.brightdata.com/scraping-automation/serp-api/introduction",
        "comment": (
            "One SERP request per search. Fast SERP is a separately provisioned product "
            "and is not mapped to the unified mode parameter."
        ),
    },
    "dataforseo": {
        "values": ["balanced"],
        "source": "https://docs.dataforseo.com/v3/serp/google/organic/live/advanced/",
        "comment": (
            "The adapter uses the Live Google Organic Advanced endpoint. Queued Standard "
            "and Priority delivery are separate pricing/latency options, not unified modes."
        ),
    },
    "openai": {
        "values": ["fast", "balanced", "deep"],
        "source": "https://platform.openai.com/docs/guides/tools-web-search",
        "comment": (
            "`search_context_size` and `reasoning.effort` map fast→low, balanced→medium, "
            "deep→high. Deep research remains a model/reasoning configuration, not a raw search tier."
        ),
    },
    "anthropic": {
        "values": ["balanced"],
        "source": "https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool",
        "comment": (
            "The adapter uses the basic `web_search_20250305` server tool. Dynamic filtering "
            "tool versions exist but are not a fast/balanced/deep search tier."
        ),
    },
    "xai": {
        "values": ["balanced"],
        "source": "https://docs.x.ai/docs/guides/live-search",
        "comment": (
            "One hosted web_search tool; search depth is model-mediated rather than a "
            "named fast/deep API parameter."
        ),
    },
}

PRICING_META: dict[str, dict[str, str]] = {
    "octen": {
        "value": "balanced/search: $1",
        "source_url": "https://docs.octen.ai/overview/pricing",
        "comment": "Current promotional Web Search price per 1,000 API calls; full content is billed separately by tokens.",
    },
    "exa": {
        "value": "fast/balanced: $7; deep: $12; deep reasoning: $15",
        "source_url": "https://exa.ai/pricing",
        "comment": "Per 1K requests with up to 10 results; summaries and additional results are billed separately.",
    },
    "parallel": {
        "value": "search: $1-$5; task: $5-$2,400",
        "source_url": "https://parallel.ai/pricing",
        "comment": "Search varies by mode; Task processors range from Lite through Ultra8x per 1K requests.",
    },
    "tavily": {
        "value": "fast/basic: ~$8; balanced/advanced: ~$16; deep/research: plan/model dependent",
        "source_url": "https://help.tavily.com/articles/8816424538-pricing",
        "comment": "Uses API credits; pay-as-you-go credits are listed at $0.008/credit, with higher-depth calls consuming more credits.",
    },
    "brave": {
        "value": "balanced/search: $5; deep/answers: $4 + tokens",
        "source_url": "https://brave.com/search/api/",
        "comment": "Search is $5/1K requests; Answers is $4/1K plus input/output token charges.",
    },
    "keiro": {
        "value": "fast/balanced: ~$0.50; content: ~$1.50; batch: ~$0.50",
        "source_url": "https://keirolabs.cloud/",
        "comment": "Keiro docs list credit costs per v2 endpoint and headline cost per 1,000 searches.",
    },
    "seltz": {
        "value": "search: base $3 / pro $5; answer: $6-$7; fetch: $1 per 1K URLs; agent: $0.25-$2 per run",
        "source_url": "https://docs.seltz.ai/pricing",
        "comment": "Per 1,000 searches by tier; Answer bills per response, Fetch per URL and Agent per run.",
    },
    "linkup": {
        "value": "fast/standard: $5-$6; deep: $50-$55",
        "source_url": "https://docs.linkup.so/pages/documentation/platform/pricing",
        "comment": "Raw search results cost $5/$50 per 1K; sourced answers and structured output cost $6/$55.",
    },
    "perplexity": {
        "value": "search: $5; fast/sonar low: $5; balanced: $8-$10; deep/high/pro: $12-$22 + tokens",
        "source_url": "https://docs.perplexity.ai/getting-started/pricing",
        "comment": "Search API is request-only; Sonar tiers add token charges and request fees by context size/search type.",
    },
    "gemini": {
        "value": "balanced grounding: $35 + model tokens",
        "source_url": "https://cloud.google.com/generative-ai-app-builder/pricing",
        "comment": "Grounding with Google Search is billed per 1K grounded requests plus Gemini model token charges.",
    },
    "serper": {
        "value": "balanced: $1.00 starter; $0.30-$0.75 volume",
        "source_url": "https://serper.dev/",
        "comment": "Top-up credit pricing; exact per-1K rate decreases with larger credit packs.",
    },
    "serpapi": {
        "value": "balanced: $25 starter; ~$3.75-$15 volume",
        "source_url": "https://serpapi.com/pricing",
        "comment": "Monthly plan price divided by included searches; applies to all SerpApi engine rows.",
    },
    "searchapi": {
        "value": "balanced: $4 starter; $1-$3 volume",
        "source_url": "https://www.searchapi.io/pricing",
        "comment": "Pricing is plan/volume based; verify current SearchApi.io plan before budgeting.",
    },
    "you": {
        "value": "search: $5; research: $12/$50/$100/$450 by effort",
        "source_url": "https://you.com/docs/administration/billing",
        "comment": "Research prices map to lite, standard, deep, and exhaustive effort tiers.",
    },
    "jina": {
        "value": "token-based; no fixed per-query CPM",
        "source_url": "https://jina.ai/reader/",
        "comment": "Reader/Search usage is priced by tokens/usage tiers rather than a fixed per-1K query price.",
    },
    "kagi": {
        "value": "not publicly itemized per 1K for Search API",
        "source_url": "https://help.kagi.com/kagi/api/overview.html",
        "comment": "Kagi documents pay-per-use API portal billing but not a stable public Search API CPM in docs.",
    },
    "firecrawl": {
        "value": "balanced/search: 2 credits per 10 results",
        "source_url": "https://www.firecrawl.dev/pricing",
        "comment": "Convert credits to dollars from your Firecrawl plan; advanced formats and extraction add credits.",
    },
    "google_pse": {
        "value": "balanced: $5",
        "source_url": "https://support.google.com/programmable-search/answer/9069107",
        "comment": "Custom Search JSON API and Programmable Search Element paid API are listed at $5/1K queries.",
    },
    "searxng": {
        "value": "$0 API fee if self-hosted; infra/proxy costs separate",
        "source_url": "https://docs.searxng.org/",
        "comment": "Open-source self-hosted metasearch; operating costs depend on deployment.",
    },
    "duckduckgo": {
        "value": "$0 API fee via keyless DDGS client; unofficial/fragile",
        "source_url": "https://pypi.org/project/ddgs/",
        "comment": "No paid official web search API is used by anysearch's keyless fallback.",
    },
    "keenable": {
        "value": "pro/realtime: $4 pay as you go; $1 at 100 RPS+ dedicated",
        "source_url": "https://keenable.ai/pricing",
        "comment": "100,000 requests/month free; x402 pay-per-request costs $0.01/request ($10/1K).",
    },
    "tinyfish": {
        "value": "search: $0 within the free allowance; paid overage uses wallet credit",
        "source_url": "https://www.tinyfish.ai/pricing",
        "comment": "No published paid per-1K search rate to rank as a hosted list price.",
    },
    "deepseek": {
        "value": "search: $0.75; fetch: $0.75",
        "source_url": "https://api-docs.deepseek.com/guides/search/",
        "comment": "Billed per successful non-empty request, independent of count and returned results.",
    },
    "brightdata": {
        "value": "SERP: $1.30-$1.50",
        "source_url": "https://brightdata.com/pricing/serp",
        "comment": "Pay-as-you-go $1.50/1K; Scale includes 380K then $1.30/1K.",
    },
    "dataforseo": {
        "value": "standard: $0.60; priority: $1.20; live: $2",
        "source_url": "https://dataforseo.com/pricing/google-serp/google-organic-serp-api",
        "comment": "Per 1K SERP pages with up to 10 organic results; depth and operators can add charges.",
    },
    "openai": {
        "value": "web_search: $10 + model tokens",
        "source_url": "https://developers.openai.com/api/docs/pricing",
        "comment": "Tool-call fee plus search-content and generated-answer tokens at model rates.",
    },
    "anthropic": {
        "value": "web_search: $10 + model tokens",
        "source_url": "https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool",
        "comment": "Per 1K searches plus token charges for the hosted model response.",
    },
    "xai": {
        "value": "web_search: $5 + model tokens",
        "source_url": "https://docs.x.ai/developers/pricing",
        "comment": "Per 1K tool calls plus model tokens; X Search is billed separately.",
    },
}

FREE_TIER_META: dict[str, dict[str, str]] = {
    "octen": {
        "value": "$5 initial credit (~5,000 searches); 10 QPS free plan",
        "source_url": "https://docs.octen.ai/overview/pricing",
        "comment": "The $5 balance is granted after adding a payment method; the free plan's 10 QPS is a throughput limit, not a recurring call allowance.",
    },
    "exa": {
        "value": "$10/month (~1,428 base searches) + $20 signup (~2,857)",
        "source_url": "https://exa.ai/pricing",
        "comment": "Calculated from $10 recurring and $20 signup credits at the published $7 per 1K base-search rate.",
    },
    "parallel": {
        "value": "1,000 requests/month; up to $80 signup + $5/month",
        "source_url": "https://parallel.ai/pricing",
        "comment": "Parallel publishes a monthly free request allowance plus promotional signup and recurring credits.",
    },
    "tavily": {
        "value": "1,000 basic or 500 advanced searches/month; no card",
        "source_url": "https://help.tavily.com/articles/8816424538-pricing",
        "comment": "Researcher plan includes 1,000 credits monthly; basic search costs one and advanced costs two credits.",
    },
    "brave": {
        "value": "$5 credits/month (~1,000 Search requests)",
        "source_url": "https://brave.com/search/api/",
        "comment": "Credits are applied automatically each month to Search or Answers usage.",
    },
    "keiro": {
        "value": "500 searches/month; 30 req/min; no card",
        "source_url": "https://keirolabs.cloud/",
        "comment": "Explorer is a hard-capped free plan with no overage and no batch endpoint.",
    },
    "seltz": {
        "value": "$20 of free requests at signup; no card",
        "source_url": "https://docs.seltz.ai/pricing",
        "comment": "Docs FAQ; sales campaigns may grant larger promotional credits than the published figure.",
    },
    "linkup": {
        "value": "$20/month (~4,000 standard or 400 deep searches; eligible)",
        "source_url": "https://docs.linkup.so/pages/documentation/platform/pricing",
        "comment": "At raw-search rates this covers about 4,000 standard or 400 deep calls; eligibility is provider-controlled.",
    },
    "perplexity": {
        "value": "No standing free API credits documented",
        "source_url": "https://docs.perplexity.ai/docs/getting-started/api-groups",
        "comment": "Tier 0 is a rate-limit tier, not a published free-credit allowance; API usage draws from prepaid credits.",
    },
    "gemini": {
        "value": "500 grounded prompts/day on eligible Flash models",
        "source_url": "https://ai.google.dev/gemini-api/docs/pricing",
        "comment": "Free-tier Google Search grounding is shared across eligible Flash and Flash-Lite models; model availability varies.",
    },
    "serper": {
        "value": "2,500 one-time queries; no card",
        "source_url": "https://serper.dev/",
        "comment": "Complimentary signup queries do not renew monthly.",
    },
    "serpapi": {
        "value": "250 searches/month; 50/hour",
        "source_url": "https://serpapi.com/pricing",
        "comment": "Free plan applies across SerpApi engines; only successful uncached searches consume quota.",
    },
    "searchapi": {
        "value": "100 one-time requests; no card",
        "source_url": "https://www.searchapi.io/pricing",
        "comment": "Complimentary requests are for newly registered accounts and do not renew monthly.",
    },
    "you": {
        "value": "$100 signup (~20,000 searches); keyless MCP: 100/day",
        "source_url": "https://you.com/docs/welcome",
        "comment": "Signup credit covers roughly 20,000 base Search calls; the no-signup MCP profile has a separate daily limit.",
    },
    "jina": {
        "value": "10M tokens for new users; 500 RPM / 1M TPM",
        "source_url": "https://api.jina.ai/docs",
        "comment": "Free Search Foundation tier also limits concurrency to five requests.",
    },
    "kagi": {
        "value": "No free Search API allowance documented",
        "source_url": "https://help.kagi.com/kagi/api/quick-start.html",
        "comment": "API billing is separate from Kagi's consumer trial and requires a payment method or prepaid API credit.",
    },
    "firecrawl": {
        "value": "1,000 credits/month (~500 searches at 10 results)",
        "source_url": "https://www.firecrawl.dev/pricing",
        "comment": "Search costs two credits per ten results; advanced features consume additional credits.",
    },
    "google_pse": {
        "value": "100 queries/day; existing customers only",
        "source_url": "https://developers.google.com/custom-search/v1/overview",
        "comment": "Custom Search JSON API is closed to new customers; existing customers must migrate by January 1, 2027.",
    },
    "searxng": {
        "value": "No software quota when self-hosted; instance limits apply",
        "source_url": "https://docs.searxng.org/dev/search_api.html",
        "comment": "SearXNG has no vendor billing tier; capacity and upstream-engine limits depend on the deployment.",
    },
    "duckduckgo": {
        "value": "No fixed quota or API fee; upstream rate limits apply",
        "source_url": "https://pypi.org/project/ddgs/",
        "comment": "DDGS is a keyless metasearch client rather than a contracted DuckDuckGo API service.",
    },
    "keenable": {
        "value": "100,000 requests/month free; resets monthly; no card",
        "source_url": "https://docs.keenable.ai/credits",
        "comment": "Keyless public calls are not metered against the allowance but share a 1,000/hour per-IP pool.",
    },
    "tinyfish": {
        "value": "12,000 searches/day free; 30 req/min; no card",
        "source_url": "https://www.tinyfish.ai/pricing",
        "comment": "The daily allowance resets at 00:00 UTC; Fetch is separately free to 1,000 URLs/day.",
    },
    "deepseek": {
        "value": "No recurring direct Search allowance published",
        "source_url": "https://api-docs.deepseek.com/guides/search/",
        "comment": "Direct Search/Fetch usage is billed; server-side tool promotions are separate.",
    },
    "brightdata": {
        "value": "5,000 SERP requests/month free; no card",
        "source_url": "https://brightdata.com/pricing/serp",
        "comment": "The free trial is a monthly request allowance, not a paid per-query rate.",
    },
    "dataforseo": {
        "value": "$1 trial credit; $50 prepaid minimum",
        "source_url": "https://dataforseo.com/pricing/google-serp/google-organic-serp-api",
        "comment": "The sandbox is sample-only and separate from live billing.",
    },
    "openai": {
        "value": "No recurring free web_search allowance verified",
        "source_url": "https://developers.openai.com/api/docs/pricing",
        "comment": "Model usage and web-search tool calls are billed on the same API account.",
    },
    "anthropic": {
        "value": "No recurring free web_search allowance verified",
        "source_url": "https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool",
        "comment": "Web search is billed per search plus model token usage.",
    },
    "xai": {
        "value": "No recurring free web_search allowance verified",
        "source_url": "https://docs.x.ai/developers/pricing",
        "comment": "Web search tool calls and model tokens are billed on the xAI account.",
    },
}

P50_LATENCY_META: dict[str, dict] = {
    "octen": {
        "value": "Web Search: 62 ms p50; 68 ms p90",
        "source_url": "https://octen.ai/blog/1",
        "comment": (
            "Provider-reported March 2026 result. Octen publishes 62 ms p50; the 68 ms p90 "
            "comes from an archived screenshot/OCR record. No independent API rerun was found."
        ),
        "links": {
            "Provider claim": "https://octen.ai/blog/1",
            "Screenshot record": (
                "https://krabarena.com/claims/"
                "octen-s-screenshot-reports-a-62-ms-p50-web-search-win"
            ),
        },
    },
    "exa": {
        "value": (
            "instant: 0.36s p50 / 0.52s p95; fast: 0.67s / 1.34s; "
            "auto: ~1.2s; deep: 4.3s avg"
        ),
        "source_url": "https://proxyway.com/research/search-apis-2026-report",
        "comment": (
            "Instant and fast percentiles are independent: three runs of 2,000 queries from "
            "the US East Coast. Auto and deep are current provider-reported benchmark figures."
        ),
        "links": {
            "Independent benchmark": "https://proxyway.com/research/search-apis-2026-report",
            "Provider tiers": "https://exa.ai/products/search",
        },
    },
    "tavily": {
        "value": (
            "ultra-fast: 0.37s p50 / 0.46s p95; "
            "fast/basic/advanced/research: not published"
        ),
        "source_url": "https://proxyway.com/research/search-apis-2026-report",
        "comment": (
            "Ultra-fast is independently measured across three 2,000-query runs from the US "
            "East Coast. Tavily documents its other depth tiers but not percentile latency."
        ),
        "links": {
            "Independent benchmark": "https://proxyway.com/research/search-apis-2026-report",
            "Depth documentation": "https://docs.tavily.com/api-reference/endpoint/search",
        },
    },
    "parallel": {
        "value": (
            "Search turbo: 0.216s p50; basic: 1.3s; advanced: 2.7s; "
            "Task: 10s–2h by processor"
        ),
        "source_url": "https://parallel.ai/benchmarks",
        "comment": (
            "Turbo is Parallel's vendor-run July 2026 p50 from us-central. Basic and advanced "
            "are competitor-run figures published by Exa. Task API ranges are provider docs "
            "and vary from lite-fast (10–20s) through ultra8x (5m–2h)."
        ),
        "links": {
            "Turbo benchmark": "https://parallel.ai/benchmarks",
            "Basic and advanced": "https://exa.ai/products/search",
            "Task processors": (
                "https://docs.parallel.ai/task-api/guides/choose-a-processor"
            ),
        },
    },
    "linkup": {
        "value": (
            "fast: <1s; standard: 1–3s; deep: 5–30s; "
            "independent unspecified mode: 1.55s p50 / 2.36s p95"
        ),
        "source_url": (
            "https://docs.linkup.so/pages/documentation/endpoints/search/overview"
        ),
        "comment": (
            "Tier ranges are provider documentation. The independent January 2026 benchmark "
            "predates Linkup fast's February beta and did not name the tested depth."
        ),
        "links": {
            "Tier ranges": (
                "https://docs.linkup.so/pages/documentation/endpoints/search/overview"
            ),
            "Independent benchmark": "https://proxyway.com/research/search-apis-2026-report",
        },
    },
    "keiro": {
        "value": (
            "Flash: 0.312s p50 / 1.1s p99; indexed: 0.487s p50; "
            "balanced/deep: not published"
        ),
        "source_url": (
            "https://keirolabs.cloud/blogs/ai-agents/"
            "ai-agent-search-benchmarks-keiro-vs-competitors/"
        ),
        "comment": (
            "Provider-run May 2026 benchmark of 1,000 agent queries. No independent rerun or "
            "latency distribution for Keiro's balanced and deep paths was found."
        ),
        "links": {
            "Provider benchmark": (
                "https://keirolabs.cloud/blogs/ai-agents/"
                "ai-agent-search-benchmarks-keiro-vs-competitors/"
            ),
        },
    },
    "seltz": {
        "value": "base: >200 ms; pro: 200–500 ms (provider tier ranges)",
        "source_url": "https://docs.seltz.ai/pricing",
        "comment": (
            "Seltz publishes tier latency bands, not percentiles, and no independent "
            "benchmark of its API was found."
        ),
    },
    "brave": {
        "value": "Web: 0.77s p50 / 1.19s p95; Answers/research: not published",
        "source_url": "https://proxyway.com/research/search-apis-2026-report",
        "comment": (
            "Web Search is independently measured across three 2,000-query runs from the US "
            "East Coast. Brave publishes no percentile latency for Answers or research mode."
        ),
        "links": {
            "Independent benchmark": "https://proxyway.com/research/search-apis-2026-report",
            "Provider API": "https://brave.com/search/api/",
        },
    },
    "perplexity": {
        "value": (
            "Search: 0.35s p50 / 0.47s p95 independent; "
            "0.358s p50 / 0.763s p95 provider; Sonar/deep: not published"
        ),
        "source_url": "https://proxyway.com/research/search-apis-2026-report",
        "comment": (
            "Independent figures use three 2,000-query runs from the US East Coast. "
            "Perplexity's reproducible 2025 vendor benchmark ran from AWS us-east-1."
        ),
        "links": {
            "Independent benchmark": "https://proxyway.com/research/search-apis-2026-report",
            "Provider benchmark": (
                "https://research.perplexity.ai/articles/"
                "architecting-and-evaluating-an-ai-first-search-api"
            ),
        },
    },
    "you": {
        "value": (
            "Search: 0.73s p50 / 1.22s p95 independent; 0.445s p50 provider; "
            "Research: 5–60s by effort"
        ),
        "source_url": "https://proxyway.com/research/search-apis-2026-report",
        "comment": (
            "Search percentiles are independent three-run results; You separately reports "
            "445 ms p50. Research's provider range spans effort levels but is not broken out "
            "into lite, standard, deep, exhaustive, and frontier percentiles."
        ),
        "links": {
            "Independent benchmark": "https://proxyway.com/research/search-apis-2026-report",
            "Provider p50": "https://you.com/resources/api-latency",
            "Research range": "https://you.com/resources/building-with-the-research-api",
        },
    },
    "jina": {
        "value": (
            "Search: 0.75s p50 / 1.32s p95 independent; "
            "2.5s provider-reported average"
        ),
        "source_url": "https://proxyway.com/research/search-apis-2026-report",
        "comment": (
            "Independent percentiles use three 2,000-query runs from the US East Coast. "
            "Jina's current rate-limit table reports a 2.5-second average for s.jina.ai."
        ),
        "links": {
            "Independent benchmark": "https://proxyway.com/research/search-apis-2026-report",
            "Provider average": "https://jina.ai/deepsearch/",
        },
    },
    "firecrawl": {
        "value": "Search: <2s avg cited workload; search + scrape: ~4–5s; 3.4s p95 overall",
        "source_url": (
            "https://www.firecrawl.dev/glossary/web-search-apis/"
            "search-latency-ai-agents"
        ),
        "comment": (
            "Provider-reported figures with different scopes: a cited Stanford workload "
            "averaged under two seconds per search, search plus scrape is about 4–5 seconds, "
            "and Firecrawl advertises 3.4 seconds p95 across millions of pages."
        ),
        "links": {
            "Search workload": (
                "https://www.firecrawl.dev/glossary/web-search-apis/"
                "search-latency-ai-agents"
            ),
            "Search plus scrape": "https://www.firecrawl.dev/blog/llm-grounding",
            "Overall p95": "https://github.com/firecrawl/firecrawl",
        },
    },
    "serper": {
        "value": "Search: 0.69s p50 / 1.15s p95",
        "source_url": "https://proxyway.com/research/search-apis-2026-report",
        "comment": (
            "Independent result from three runs of 2,000 randomly generated queries from a "
            "US East Coast server."
        ),
        "links": {
            "Independent benchmark": "https://proxyway.com/research/search-apis-2026-report",
        },
    },
    "searchapi": {
        "value": "Light API: 1.07s p50 / 2.23s p95; standard API: not published",
        "source_url": "https://proxyway.com/research/search-apis-2026-report",
        "comment": (
            "Independent three-run benchmark. The figure is for SearchAPI Light; the standard "
            "Google endpoint used by anysearch was not separately reported."
        ),
        "links": {
            "Independent benchmark": "https://proxyway.com/research/search-apis-2026-report",
        },
    },
    "serpapi": {
        "value": (
            "Light API: 1.28s p50 independent; fastest Google API: "
            "0.73s avg / 1.45s p99 vendor-run"
        ),
        "source_url": "https://proxyway.com/research/search-apis-2026-report",
        "comment": (
            "Independent p50 is for SerpApi Light, not a specific engine. SerpApi's own "
            "100-plus-query comparison reports average and p99 for its fastest Google API; "
            "anysearch engine-specific latency remains unreported."
        ),
        "links": {
            "Independent benchmark": "https://proxyway.com/research/search-apis-2026-report",
            "Provider benchmark": (
                "https://serpapi.com/blog/who-has-the-fastest-google-search-api/"
            ),
        },
    },
    "google_pse": {
        "value": "No published distribution; each response includes server searchTime",
        "source_url": (
            "https://developers.google.com/custom-search/v1/reference/rest/v1/Search"
        ),
        "comment": (
            "Google exposes per-request server search time in searchInformation, but publishes "
            "no aggregate p50/p90/p95 latency for Custom Search JSON API."
        ),
    },
    "gemini": {
        "value": "No published Google Search grounding latency distribution",
        "source_url": "https://ai.google.dev/gemini-api/docs/google-search",
        "comment": (
            "Grounding may issue one or multiple searches and includes model generation time. "
            "No comparable public latency percentile or tier range was found."
        ),
    },
    "kagi": {
        "value": "No published Search API latency distribution",
        "source_url": "https://help.kagi.com/kagi/api/search.html",
        "comment": (
            "Kagi publishes browser-page speed measurements, but those are not API response "
            "latency and are intentionally excluded."
        ),
    },
    "searxng": {
        "value": "Deployment-dependent; no portable p50/p90/p95",
        "source_url": "https://docs.searxng.org/admin/settings/settings_search/",
        "comment": (
            "Latency depends on the self-hosted instance, enabled upstream engines, and timeout "
            "configuration, so a provider-wide number would be misleading."
        ),
    },
    "duckduckgo": {
        "value": "No contracted API latency distribution for the DDGS fallback",
        "source_url": "https://pypi.org/project/ddgs/",
        "comment": (
            "anysearch uses the keyless DDGS metasearch client rather than an official "
            "DuckDuckGo Search API with a published latency SLA."
        ),
    },
    "keenable": {
        "value": "No published p50/p90/p95 API latency",
        "source_url": "https://docs.keenable.ai/api-reference/search",
        "comment": "Keenable documents modes, not percentile latency; no independent rerun was found.",
    },
    "tinyfish": {
        "value": "No published p50/p90/p95 API latency",
        "source_url": "https://docs.tinyfish.ai/search-api/reference",
        "comment": "TinyFish publishes rate and billing limits, not response-time percentiles.",
    },
    "deepseek": {
        "value": "No published p50/p90/p95 Search latency",
        "source_url": "https://api-docs.deepseek.com/guides/search/",
        "comment": "The guide publishes QPS limits and per-request pricing, not latency percentiles.",
    },
    "brightdata": {
        "value": "Under 1 second per request claimed; no percentile distribution",
        "source_url": "https://docs.brightdata.com/scraping-automation/serp-api/introduction",
        "comment": "Bright Data states sub-second SERP responses but does not publish p50/p95 figures.",
    },
    "dataforseo": {
        "value": "Live endpoint: no published percentile; queued Standard averages ~5 min",
        "source_url": "https://dataforseo.com/pricing/google-serp/google-organic-serp-api",
        "comment": "The adapter uses Live; queued delivery times are a different product mode.",
    },
    "openai": {
        "value": "No published search-tool latency distribution",
        "source_url": "https://platform.openai.com/docs/guides/tools-web-search",
        "comment": "Latency depends on the model, reasoning effort, search context size and number of tool calls.",
    },
    "anthropic": {
        "value": "No published search-tool latency distribution",
        "source_url": "https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool",
        "comment": "Latency depends on the model and how many server-side searches the model runs.",
    },
    "xai": {
        "value": "No published search-tool latency distribution",
        "source_url": "https://docs.x.ai/docs/guides/live-search",
        "comment": "Latency is model-mediated and not reported as an API percentile.",
    },
}

# Per-feature support overrides (when code supports more/less than capabilities frozenset).
SUPPORT_OVERRIDE: dict[str, dict[str, str]] = {
    "google_pse": {
        "domains": "partial",
        "date": "partial",
    },
    "perplexity": {
        "answer": "full",
        "country": "partial",
    },
    "you": {
        "answer": "full",
        "date": "partial",
        "content": "partial",
    },
    "brave": {
        "answer": "full",
        "content": "partial",
    },
    "tavily": {
        "content": "partial",
    },
    "parallel": {
        "answer": "full",
    },
    "keiro": {
        "content": "full",
    },
    "serpapi_yandex": {
        "news": "none",
    },
    "keenable": {
        "domains": "partial",
        "content": "partial",
        "highlights": "partial",
    },
    "brightdata": {
        "safe_search": "partial",
    },
    "dataforseo": {
        "domains": "partial",
    },
    "openai": {
        "domains": "partial",
    },
    "xai": {
        "domains": "partial",
    },
}

# Extra matrix footnotes (appended to generated provider notes).
MATRIX_NOTES: dict[str, str] = {
    "octen": (
        "Web Search (`POST /search`) is wired in both anysearch SDKs. The published 62 ms p50 "
        "is a provider claim, not an independently reproduced benchmark."
    ),
    "perplexity": (
        "Search API (`POST /search`) is in the anysearch SDK; Sonar (`POST /chat/completions`) "
        "is documented in the matrix but not wired in the SDK yet."
    ),
    "you": (
        "Search API (`POST /v1/search`) is in the anysearch SDK; Research API (`POST /v1/research`) "
        "is documented in the matrix but not wired in the SDK yet."
    ),
    "brave": (
        "Web/news Search API is in the anysearch SDK; Answers API (`/res/v1/chat/completions`) "
        "is documented in the matrix but not wired in the SDK yet."
    ),
    "parallel": (
        "Search API is in the anysearch SDK; Task API (`POST /v1/tasks/runs`) is documented "
        "in the matrix but not wired in the SDK yet."
    ),
    "keiro": (
        "SDK maps default v2 search to `/api/v2/keiro`, `mode=fast` to "
        "`/api/v2/search/flash`, and `include_content=true` to `/api/v2/search/content`."
    ),
    "tavily": (
        "Search API is in the anysearch SDK; Research API (`POST /research`) is documented "
        "in the matrix (use `tavily-python` `research()` / `get_research()`)."
    ),
    "keenable": (
        "Search API (`POST /v1/search`) is in both SDKs. `mode=fast` uses the realtime SKU "
        "and `balanced`/`deep` use pro; only one include domain maps to `site`, and full "
        "page text requires Keenable's separate Fetch API."
    ),
    "tinyfish": (
        "Search API (`GET https://api.search.tinyfish.ai`) is in both SDKs. The endpoint has "
        "no result-count parameter, so results are trimmed to `max_results` client-side; "
        "page bodies come from the separate Fetch API."
    ),
    "deepseek": (
        "Raw Search API (`POST /v1/tools/search`) is in both SDKs. Domain, language and date "
        "filters use DeepSeek's documented query operators; `need_content` maps to "
        "`include_content`."
    ),
    "brightdata": (
        "SERP API is in both SDKs through one configured zone. Google is the default engine "
        "and `engine=\"bing\"` switches to Bing; results come from parsed JSON organic items."
    ),
    "dataforseo": (
        "Live Google Organic Advanced (`POST /v3/serp/google/organic/live/advanced`) is in both "
        "SDKs with HTTP Basic auth. `DATAFORSEO_LOCATION_CODE` selects the market and defaults "
        "to 2840 (United States)."
    ),
    "openai": (
        "Model-hosted `web_search` in the Responses API is in both SDKs. Results are the "
        "response's `url_citation` annotations; the generated text is returned in `answer`."
    ),
    "anthropic": (
        "The Claude `web_search_20250305` server tool is in both SDKs. Results come from "
        "`web_search_tool_result` blocks and citations; generated text is returned in `answer`."
    ),
    "xai": (
        "The xAI `web_search` tool in the Responses API is in both SDKs. Results come from "
        "`url_citation` annotations or the top-level `citations` list; generated text is "
        "returned in `answer`."
    ),
    "seltz": (
        "Search (`POST /v1/search`) and Answer (`POST /v1/answer`) are in both SDKs. "
        "`scope` selects the vertical (web, news, wikipedia, people, companies, "
        "financial-reports) so `search_type=news` maps to `scope=\"news\"`. Documents carry "
        "URLs, snippets, content and structured properties but no per-result title, so "
        "`title` stays unset unless `properties` supplies one. Answer requests have no "
        "domain or date filters, so domain filters become `site:` operators in the query "
        "and date filters are dropped."
    ),
}

# Per-feature comments and doc anchors (slug → feature key → {source, comment}).
# Omitted keys fall back to generic labels from the generator.
FEATURE_META: dict[str, dict[str, dict[str, str]]] = {
    "octen": {
        "domains": {
            "source": "https://docs.octen.ai/api-reference/search",
            "comment": "`include_domains` / `exclude_domains` on POST /search.",
        },
        "language": {
            "source": "https://docs.octen.ai/api-reference/search",
            "comment": "`language` accepts ISO 639-1 language codes.",
        },
        "date": {
            "source": "https://docs.octen.ai/api-reference/search",
            "comment": "`time_basis=published` with ISO 8601 `start_time` / `end_time`.",
        },
        "safe_search": {
            "source": "https://docs.octen.ai/api-reference/search",
            "comment": "`safesearch` accepts `off` or `strict`; anysearch moderate maps to strict.",
        },
        "content": {
            "source": "https://docs.octen.ai/api-reference/search",
            "comment": "`full_content.enable=true` returns page content.",
        },
        "highlights": {
            "source": "https://docs.octen.ai/api-reference/search",
            "comment": "`highlight.enable=true` returns a query-relevant excerpt.",
        },
        "news": {
            "source": "https://docs.octen.ai/api-reference/search",
            "comment": "`topic=news` selects news-focused results.",
        },
    },
    "exa": {
        "domains": {
            "source": "https://exa.ai/docs/reference/search",
            "comment": "`includeDomains` / `excludeDomains` on POST /search.",
        },
        "country": {
            "source": "https://exa.ai/docs/reference/search",
            "comment": "`userLocation` (ISO country code) biases results.",
        },
        "date": {
            "source": "https://exa.ai/docs/reference/search",
            "comment": "`startPublishedDate` / `endPublishedDate` (ISO dates).",
        },
        "safe_search": {
            "source": "https://exa.ai/docs/reference/search",
            "comment": "`moderation: true` enables content filtering.",
        },
        "content": {
            "source": "https://exa.ai/docs/reference/search",
            "comment": "`contents.text` (or highlights) in the request body.",
        },
        "summary": {
            "source": "https://exa.ai/docs/reference/search",
            "comment": "`contents.summary` returns an AI summary per result.",
        },
        "highlights": {
            "source": "https://exa.ai/docs/reference/search-best-practices",
            "comment": "`contents.highlights` — query-relevant excerpts (~10× fewer tokens than full text).",
        },
        "news": {
            "source": "https://exa.ai/docs/reference/search",
            "comment": "`category: news` or `type` tuned for news-style retrieval.",
        },
    },
    "tavily": {
        "domains": {
            "source": "https://docs.tavily.com/documentation/api-reference/endpoint/search",
            "comment": (
                "Search API: `include_domains` / `exclude_domains` (max 300). Research API has no domain filter."
            ),
        },
        "country": {
            "source": "https://docs.tavily.com/documentation/api-reference/endpoint/search",
            "comment": (
                "Search API `country` (topic `general` only). Not on Research API."
            ),
        },
        "date": {
            "source": "https://docs.tavily.com/documentation/api-reference/endpoint/search",
            "comment": (
                "Search API `start_date` / `end_date` or `time_range`. Research API has no date filter."
            ),
        },
        "answer": {
            "source": "https://docs.tavily.com/documentation/api-reference/endpoint/research",
            "comment": (
                "Search: `include_answer` (`basic`/`advanced`) short LLM blurb from results. "
                "Research: completed task `content` is a full cited research report."
            ),
        },
        "content": {
            "source": "https://docs.tavily.com/documentation/api-reference/endpoint/search",
            "comment": (
                "Search: `include_raw_content` per result. Research: `sources[]` URLs + optional `output_schema`."
            ),
        },
        "snippet": {
            "source": "https://docs.tavily.com/documentation/api-reference/endpoint/search",
            "comment": (
                "Search API ranked result snippets. Research API returns a report only — no SERP list."
            ),
        },
        "news": {
            "source": "https://docs.tavily.com/documentation/api-reference/endpoint/search",
            "comment": "Search API `topic`: `news`. Research API has no news topic.",
        },
    },
    "parallel": {
        "domains": {
            "source": "https://docs.parallel.ai/search/advanced-search-settings",
            "comment": (
                "Search API: `advanced_settings.source_policy` domain allow/deny. "
                "Task API has no domain filter knob."
            ),
        },
        "country": {
            "source": "https://docs.parallel.ai/search/advanced-search-settings",
            "comment": (
                "Search API `advanced_settings.location` (ISO 3166-1 alpha-2). Not on Task API."
            ),
        },
        "date": {
            "source": "https://docs.parallel.ai/search/advanced-search-settings",
            "comment": (
                "Search API `source_policy.after_date` for freshness. Task API has no date filter."
            ),
        },
        "answer": {
            "source": "https://docs.parallel.ai/task-api/guides/access-research-basis",
            "comment": (
                "Task API synthesized output plus `basis` (citations, reasoning, confidence). "
                "Search API returns ranked excerpts only."
            ),
        },
        "content": {
            "source": "https://docs.parallel.ai/api-reference/search/search",
            "comment": (
                "Search API: pre-compressed excerpts (`excerpt_settings` optional). "
                "Task API: text/JSON/markdown via `task_spec.output_schema`."
            ),
        },
        "snippet": {
            "source": "https://docs.parallel.ai/search/modes",
            "comment": (
                "Search API ranked result excerpts. Task API is not a snippet SERP — structured task output."
            ),
        },
        "highlights": {
            "source": "https://docs.parallel.ai/search/best-practices",
            "comment": "Ranked excerpts per URL are the default Search API payload (not Task API).",
        },
    },
    "linkup": {
        "domains": {
            "source": "https://docs.linkup.so/pages/documentation/endpoints/search/reference",
            "comment": "`includeDomains` / `excludeDomains` arrays on POST /v1/search.",
        },
        "date": {
            "source": "https://docs.linkup.so/pages/documentation/endpoints/search/reference",
            "comment": "`fromDate` / `toDate` (YYYY-MM-DD) filter sources by publication date.",
        },
        "answer": {
            "source": "https://docs.linkup.so/pages/documentation/endpoints/search/overview",
            "comment": "`outputType`: `sourcedAnswer` returns a cited natural-language answer.",
        },
        "content": {
            "source": "https://docs.linkup.so/pages/documentation/endpoints/search/overview",
            "comment": "`outputType`: `searchResults` with page content in standard/deep depths.",
        },
    },
    "keiro": {
        "content": {
            "source": "https://keirolabs.cloud/",
            "comment": (
                "`/api/v2/search/content` returns full page markdown (`full_text`) and optional chunks."
            ),
        },
        "snippet": {
            "source": "https://keirolabs.cloud/",
            "comment": "`results[]` include title, URL, snippet, score, and optional published date.",
        },
    },
    "seltz": {
        "domains": {
            "source": "https://docs.seltz.ai/api-reference/search",
            "comment": "`include_domains` / `exclude_domains` on POST /v1/search.",
        },
        "date": {
            "source": "https://docs.seltz.ai/api-reference/search",
            "comment": "`from_date` / `to_date` accept ISO dates, datetimes, or `now-7d` offsets.",
        },
        "content": {
            "source": "https://docs.seltz.ai/api-reference/search",
            "comment": "`fields.content` selects document text (on by default when `fields` is unset).",
        },
        "highlights": {
            "source": "https://docs.seltz.ai/api-reference/search",
            "comment": "`fields.snippets` returns the document's highest-scoring passages.",
        },
        "news": {
            "source": "https://docs.seltz.ai/api-reference/search",
            "comment": "`scope=\"news\"` restricts results to the news vertical.",
        },
        "answer": {
            "source": "https://docs.seltz.ai/api-reference/answer",
            "comment": "Separate `POST /v1/answer` endpoint returns a cited Markdown answer plus citations.",
        },
        "snippet": {
            "source": "https://docs.seltz.ai/api-reference/search",
            "comment": "`documents[].snippets[]` carry the passage text; documents have no title field.",
        },
    },
    "brave": {
        "country": {
            "source": "https://api-dashboard.search.brave.com/app/documentation/web-search/get-started",
            "comment": (
                "`country` on web/news SERP. Answers API does not expose the same filters."
            ),
        },
        "language": {
            "source": "https://api-dashboard.search.brave.com/app/documentation/web-search/get-started",
            "comment": (
                "`search_lang` and `ui_lang` on web search. Not on Answers chat completions."
            ),
        },
        "date": {
            "source": "https://api-dashboard.search.brave.com/app/documentation/web-search/get-started",
            "comment": (
                "Web/news `freshness` presets (`pd`, `pw`, `pm`, `py`) or custom range. Answers: none."
            ),
        },
        "safe_search": {
            "source": "https://api-dashboard.search.brave.com/app/documentation/web-search/get-started",
            "comment": "Web/news `safesearch`: `off`, `moderate`, `strict`.",
        },
        "answer": {
            "source": "https://api-dashboard.search.brave.com/app/documentation/ai-grounding",
            "comment": (
                "Answers API: OpenAI-compatible grounded completion with citations. "
                "Web search returns SERP JSON only (no LLM answer field)."
            ),
        },
        "content": {
            "source": "https://api-dashboard.search.brave.com/app/documentation/ai-grounding",
            "comment": (
                "Answers API embeds cited source URLs in the completion. Web search has snippets, not full pages."
            ),
        },
        "snippet": {
            "source": "https://api-dashboard.search.brave.com/app/documentation/web-search/get-started",
            "comment": (
                "Web/news SERP snippets. Answers API has no ranked snippet list — use web search or citations."
            ),
        },
        "highlights": {
            "source": "https://api-dashboard.search.brave.com/app/documentation/web-search",
            "comment": "`extra_snippets=true` — up to 5 alternate excerpts per web result (Pro).",
        },
        "news": {
            "source": "https://api-dashboard.search.brave.com/app/documentation/web-search/get-started",
            "comment": "Dedicated `/res/v1/news/search` endpoint (not Answers API).",
        },
    },
    "perplexity": {
        "domains": {
            "source": "https://docs.perplexity.ai/docs/search/quickstart",
            "comment": (
                "`search_domain_filter` on Search API and Sonar (allowlist or `-domain` denylist)."
            ),
        },
        "country": {
            "source": "https://docs.perplexity.ai/docs/sonar/quickstart",
            "comment": (
                "Search API has no `gl` country param; Sonar supports regional bias via search options."
            ),
        },
        "language": {
            "source": "https://docs.perplexity.ai/api-reference/search-post",
            "comment": (
                "`search_language_filter` on Search API (ISO 639-1). Not exposed on Sonar chat requests."
            ),
        },
        "answer": {
            "source": "https://docs.perplexity.ai/docs/sonar/quickstart",
            "comment": (
                "Sonar assistant message — synthesized prose with citations (`/chat/completions`). "
                "Search API returns raw `results[]` only (no LLM answer field)."
            ),
        },
        "content": {
            "source": "https://docs.perplexity.ai/api-reference/search-post",
            "comment": (
                "Search API: larger `snippet` via `snippet_mode`, `max_tokens`, `max_tokens_per_page`. "
                "Sonar does not return full page bodies."
            ),
        },
        "snippet": {
            "source": "https://docs.perplexity.ai/api-reference/search-post",
            "comment": (
                "Search API `results[].snippet`. Sonar has no ranked snippet list — use Search API or citations."
            ),
        },
    },
    "gemini": {
        "answer": {
            "source": "https://ai.google.dev/gemini-api/docs/google-search",
            "comment": (
                "Grounded model text in `candidates[0].content.parts`; request with `answer=true` "
                "to populate SearchResponse.answer."
            ),
        },
        "snippet": {
            "source": "https://ai.google.dev/gemini-api/docs/google-search",
            "comment": (
                "`groundingMetadata.groundingChunks[]` — each `web.uri` / `web.title` becomes a result row."
            ),
        },
    },
    "you": {
        "domains": {
            "source": "https://you.com/docs/search/overview",
            "comment": (
                "Search: `include_domains`, `exclude_domains`, `boost_domains` (up to 500). "
                "Research: `source_control` domain lists (beta)."
            ),
        },
        "country": {
            "source": "https://you.com/docs/search/overview",
            "comment": (
                "Search: `country` (ISO 3166-1 alpha-2). Research: `source_control.country`."
            ),
        },
        "date": {
            "source": "https://you.com/docs/research/overview",
            "comment": (
                "Research API `source_control.freshness` only. Search API has no date-range filter."
            ),
        },
        "answer": {
            "source": "https://you.com/docs/api-reference/research/v1-research",
            "comment": (
                "Research `output.content` — Markdown with citations. Search returns ranked snippets only."
            ),
        },
        "content": {
            "source": "https://you.com/docs/api-reference/research/v1-research",
            "comment": (
                "Research sources include URL, title, and excerpt text. Search has no full-page body field."
            ),
        },
        "snippet": {
            "source": "https://you.com/docs/api-reference/search/v1-search",
            "comment": (
                "Search: ranked web results with snippets. Research: source excerpts in `output.sources[]`."
            ),
        },
        "highlights": {
            "source": "https://you.com/docs/api-reference/search/v1-search",
            "comment": "Search API: multiple `snippets` strings per web result. Not on Research API.",
        },
    },
    "jina": {
        "content": {
            "source": "https://jina.ai/reader/",
            "comment": "Search returns markdown page bodies unless `X-Respond-With: no-content` is set.",
        },
    },
    "kagi": {
        "snippet": {
            "source": "https://help.kagi.com/kagi/api/search.html",
            "comment": "Each result includes a `snippet`; length follows account Search settings.",
        },
    },
    "firecrawl": {
        "country": {
            "source": "https://docs.firecrawl.dev/api-reference/endpoint/search",
            "comment": "`country` — ISO country code on POST /v2/search.",
        },
        "content": {
            "source": "https://docs.firecrawl.dev/features/search",
            "comment": "`scrapeOptions.formats` (e.g. `markdown`) embeds full page text per hit.",
        },
        "news": {
            "source": "https://docs.firecrawl.dev/api-reference/endpoint/search",
            "comment": "`sources: [{\"type\": \"news\"}]` for news results.",
        },
    },
    "google_pse": {
        "domains": {
            "source": "https://developers.google.com/custom-search/v1/reference/rest/v1/cse/list",
            "comment": "Single `siteSearch` + `siteSearchFilter` (`i` include / `e` exclude)—first domain only.",
        },
        "country": {
            "source": "https://developers.google.com/custom-search/v1/reference/rest/v1/cse/list",
            "comment": "`gl` — geolocation of end user.",
        },
        "language": {
            "source": "https://developers.google.com/custom-search/v1/reference/rest/v1/cse/list",
            "comment": "`hl` UI language and `lr` lang_restrict.",
        },
        "date": {
            "source": "https://developers.google.com/custom-search/v1/reference/rest/v1/cse/list",
            "comment": "`sort=date:r:YYYYMMDD:YYYYMMDD` when both range ends are set.",
        },
        "safe_search": {
            "source": "https://developers.google.com/custom-search/v1/reference/rest/v1/cse/list",
            "comment": "`safe`: `active` or `off`.",
        },
    },
    "searxng": {
        "language": {
            "source": "https://docs.searxng.org/dev/search_api.html",
            "comment": "`language` query parameter (instance default if omitted).",
        },
        "safe_search": {
            "source": "https://docs.searxng.org/dev/search_api.html",
            "comment": "`safesearch` 0=off, 1=moderate, 2=strict.",
        },
        "answer": {
            "source": "https://docs.searxng.org/dev/search_api.html",
            "comment": "Instant answers in the `answers` array when engines provide them.",
        },
    },
    "duckduckgo": {
        "country": {
            "source": "https://pypi.org/project/ddgs/",
            "comment": "DDGS `region` / locale parameters (see package docs).",
        },
        "safe_search": {
            "source": "https://pypi.org/project/ddgs/",
            "comment": "DDGS `safesearch` mapping for web search.",
        },
    },
    "serper": {
        "country": {
            "source": "https://serper.dev/docs",
            "comment": "`gl` — country code on POST /search and /news.",
        },
        "language": {
            "source": "https://serper.dev/docs",
            "comment": "`hl` — interface language.",
        },
        "answer": {
            "source": "https://serper.dev/docs",
            "comment": "Answer box / knowledge graph surfaced in JSON when Google returns them.",
        },
        "news": {
            "source": "https://serper.dev/docs",
            "comment": "POST /news for news SERP.",
        },
    },
    "serpapi": {
        "country": {
            "source": "https://serpapi.com/search-api",
            "comment": "`gl` — country code.",
        },
        "language": {
            "source": "https://serpapi.com/search-api",
            "comment": "`hl` — language code.",
        },
        "safe_search": {
            "source": "https://serpapi.com/search-api",
            "comment": "`safe` — active or off.",
        },
        "answer": {
            "source": "https://serpapi.com/search-api",
            "comment": "Answer box fields when present in the engine JSON.",
        },
        "news": {
            "source": "https://serpapi.com/search-api",
            "comment": "`engine=google_news` (or other news engines).",
        },
    },
    "searchapi": {
        "country": {
            "source": "https://www.searchapi.io/docs/google",
            "comment": "`gl` parameter on Google engine requests.",
        },
        "language": {
            "source": "https://www.searchapi.io/docs/google",
            "comment": "`hl` — language of the SERP.",
        },
        "answer": {
            "source": "https://www.searchapi.io/docs/google",
            "comment": "Featured snippets / answer box when returned by the engine.",
        },
        "news": {
            "source": "https://www.searchapi.io/docs/google-news",
            "comment": "Use the Google News engine for news results.",
        },
    },
    "keenable": {
        "snippet": {
            "source": "https://docs.keenable.ai/api-reference/search",
            "comment": "`description` and `snippet` per result; `snippet_max_length` controls the snippet cap.",
        },
        "domains": {
            "source": "https://docs.keenable.ai/api-reference/search",
            "comment": "`site` restricts results to one domain. There is no exclude-domain parameter.",
        },
        "date": {
            "source": "https://docs.keenable.ai/api-reference/search",
            "comment": "`published_after` / `published_before` and index-date `acquired_after` / `acquired_before`.",
        },
        "content": {
            "source": "https://docs.keenable.ai/api-reference/fetch",
            "comment": "Search returns snippets only; full page markdown comes from the separate `/v1/fetch` endpoint.",
        },
        "highlights": {
            "source": "https://docs.keenable.ai/api-reference/search",
            "comment": "The single `snippet` string carries query-relevant highlights; there is no separate highlights array.",
        },
    },
    "tinyfish": {
        "snippet": {
            "source": "https://docs.tinyfish.ai/search-api/reference",
            "comment": "Every result exposes `snippet` with title, URL, site name and date fields.",
        },
        "domains": {
            "source": "https://docs.tinyfish.ai/search-api/reference",
            "comment": "`include_domains` / `exclude_domains` take comma-separated domain lists.",
        },
        "country": {
            "source": "https://docs.tinyfish.ai/search-api/reference",
            "comment": "`location` takes a two-letter country code and defaults to US.",
        },
        "language": {
            "source": "https://docs.tinyfish.ai/search-api/reference",
            "comment": "`language` takes a language code and defaults to en.",
        },
        "date": {
            "source": "https://docs.tinyfish.ai/search-api/reference",
            "comment": "`after_date` / `before_date` (YYYY-MM-DD) or `recency_minutes`; not combinable with research-paper mode.",
        },
        "news": {
            "source": "https://docs.tinyfish.ai/search-api/reference",
            "comment": "`domain_type=news` returns news results with publisher and date fields.",
        },
    },
    "deepseek": {
        "domains": {
            "source": "https://api-docs.deepseek.com/guides/search/",
            "comment": "`site:` and `-site:` query operators; multiple sites are joined with OR.",
        },
        "language": {
            "source": "https://api-docs.deepseek.com/guides/search/",
            "comment": "`lang:` query operator accepts comma-separated language codes.",
        },
        "date": {
            "source": "https://api-docs.deepseek.com/guides/search/",
            "comment": "`after:` / `before:` query operators accept years or YYYY-MM-DD dates.",
        },
        "content": {
            "source": "https://api-docs.deepseek.com/guides/search/",
            "comment": "`need_content=true` fills the `content` field.",
        },
        "summary": {
            "source": "https://api-docs.deepseek.com/guides/search/",
            "comment": "Each result has a long model-readable `summary` alongside the short snippet.",
        },
    },
    "brightdata": {
        "domains": {
            "source": "https://docs.brightdata.com/scraping-automation/serp-api/introduction",
            "comment": "`site:` / `-site:` operators in the proxied Google or Bing query.",
        },
        "country": {
            "source": "https://docs.brightdata.com/scraping-automation/serp-api/introduction",
            "comment": "Google `gl` or Bing `cc` country parameter.",
        },
        "language": {
            "source": "https://docs.brightdata.com/scraping-automation/serp-api/introduction",
            "comment": "Google `hl` or Bing `setlang` language parameter.",
        },
        "date": {
            "source": "https://docs.brightdata.com/scraping-automation/serp-api/introduction",
            "comment": "Google `tbs=cdr:1,cd_min:…,cd_max:…`; Bing date filtering is not mapped.",
        },
        "safe_search": {
            "source": "https://docs.brightdata.com/scraping-automation/serp-api/introduction",
            "comment": "Google `safe=active|off`; moderate and strict both map to active.",
        },
        "news": {
            "source": "https://docs.brightdata.com/scraping-automation/serp-api/introduction",
            "comment": "Google `tbm=nws` news vertical through the same SERP zone.",
        },
        "engine": {
            "source": "https://docs.brightdata.com/scraping-automation/serp-api/introduction",
            "comment": "`engine=\"google\"` (default) or `engine=\"bing\"`.",
        },
    },
    "dataforseo": {
        "domains": {
            "source": "https://docs.dataforseo.com/v3/serp/google/organic/live/advanced/",
            "comment": "`site:` / `-site:` query operators; operator queries are billed at a higher rate.",
        },
        "language": {
            "source": "https://docs.dataforseo.com/v3/serp/google/organic/live/advanced/",
            "comment": "`language_code` accepts ISO language codes.",
        },
    },
    "openai": {
        "domains": {
            "source": "https://platform.openai.com/docs/guides/tools-web-search",
            "comment": "Tool `filters.allowed_domains` for includes; excluded domains are appended as `-site:` operators.",
        },
        "answer": {
            "source": "https://platform.openai.com/docs/guides/tools-web-search",
            "comment": "The model's `output_text` is returned in `answer`, sourced from `url_citation` annotations.",
        },
    },
    "anthropic": {
        "domains": {
            "source": "https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool",
            "comment": "Tool `allowed_domains` / `blocked_domains`.",
        },
        "answer": {
            "source": "https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool",
            "comment": "Text blocks form the cited answer; results come from web-search result blocks and citations.",
        },
    },
    "xai": {
        "domains": {
            "source": "https://docs.x.ai/docs/guides/live-search",
            "comment": "Tool `filters.allowed_domains` / `filters.excluded_domains`.",
        },
        "answer": {
            "source": "https://docs.x.ai/docs/guides/live-search",
            "comment": "The model's `output_text` is returned in `answer` with URL citations.",
        },
    },
}

# Extra matrix columns: synthesis / research APIs (same API keys as base provider, different endpoint).
# Empty — multi-product providers are merged into base columns (see MODE_META / FEATURE_META).
AI_MATRIX_PRODUCTS: tuple[dict[str, str | list[str] | dict[str, tuple[str, str, str]]], ...] = ()

VIA_SUFFIX = " · "  # display suffix for multi-product columns (e.g. "Research · You.com")


def ai_matrix_display(product: str, brand: str) -> str:
    return f"{product}{VIA_SUFFIX}{brand}"


# Extra matrix columns: one per SerpApi `engine=` backend (replaces a single SerpApi column).
SERPAPI_MATRIX_ENGINES: tuple[dict[str, str], ...] = (
    {
        "engine": "google",
        "brand": "Google",
        "docs": "https://serpapi.com/search-api",
        "website": "https://www.google.com",
        "news_engine": "google_news",
    },
    {
        "engine": "bing",
        "brand": "Bing",
        "docs": "https://serpapi.com/bing-search-api",
        "website": "https://www.bing.com",
        "news_engine": "bing_news",
    },
    {
        "engine": "baidu",
        "brand": "Baidu",
        "docs": "https://serpapi.com/baidu-search-api",
        "website": "https://www.baidu.com",
        "news_engine": "baidu_news",
    },
    {
        "engine": "yandex",
        "brand": "Yandex",
        "docs": "https://serpapi.com/yandex-search-api",
        "website": "https://yandex.com",
        "news_engine": "",
    },
    {
        "engine": "duckduckgo",
        "brand": "DuckDuckGo",
        "docs": "https://serpapi.com/duckduckgo-search-api",
        "website": "https://duckduckgo.com",
        "news_engine": "duckduckgo_news",
    },
    {
        "engine": "yahoo",
        "brand": "Yahoo",
        "docs": "https://serpapi.com/yahoo-search-api",
        "website": "https://www.yahoo.com",
        "news_engine": "yahoo",
    },
)


def serpapi_matrix_slug(engine: str) -> str:
    return f"serpapi_{engine}"


def serpapi_matrix_display(brand: str) -> str:
    return f"{brand} · SerpApi"


PARTIAL_NOTES: dict[str, dict[str, str]] = {
    "serper": {
        "answer": "Answer only when the SERP includes an answer box (not explicitly requested).",
    },
    "serpapi": {
        "answer": "Answer only when the SERP includes an answer box (not explicitly requested).",
    },
    "searchapi": {
        "answer": "Answer only when the SERP includes an answer box (not explicitly requested).",
    },
    "google_pse": {
        "domains": "Single include or exclude domain via siteSearch (first list item).",
        "date": "Date range via sort=date:r:start:end (Custom Search JSON API).",
    },
    "searxng": {
        "answer": "Returns instant-answer text from the answers field when available.",
    },
}


def _register_serpapi_matrix_meta() -> None:
    """Populate FEATURE_META / PARTIAL_NOTES for serpapi_<engine> matrix slugs."""
    for entry in SERPAPI_MATRIX_ENGINES:
        slug = serpapi_matrix_slug(entry["engine"])
        docs = entry["docs"]
        engine = entry["engine"]
        news = entry.get("news_engine") or ""
        locale: dict[str, dict[str, str]] = {}
        if engine == "google":
            locale = {
                "country": {"source": docs, "comment": "`gl` — country code on `engine=google`."},
                "language": {"source": docs, "comment": "`hl` — language code."},
                "safe_search": {"source": docs, "comment": "`safe`: `active` or `off`."},
            }
        elif engine == "bing":
            locale = {
                "country": {"source": docs, "comment": "`cc` — country code on `engine=bing`."},
                "language": {"source": docs, "comment": "`setlang` — UI/search language."},
                "safe_search": {
                    "source": docs,
                    "comment": "`safe_search`: off, moderate, strict.",
                },
            }
        elif engine == "duckduckgo":
            locale = {
                "country": {
                    "source": docs,
                    "comment": "`kl` region tag (e.g. us-en) combines country + language.",
                },
                "language": {"source": docs, "comment": "Set via `kl` (e.g. us-en, uk-en)."},
                "safe_search": {"source": docs, "comment": "`safe_search` on DuckDuckGo engine."},
            }
        elif engine == "yandex":
            locale = {
                "country": {"source": docs, "comment": "`lr` — Yandex region id when supported."},
                "language": {
                    "source": docs,
                    "comment": "Language via Yandex-specific params (see SerpApi docs).",
                },
            }
        elif engine == "baidu":
            locale = {
                "language": {
                    "source": docs,
                    "comment": "Language filter via Baidu-specific params (`ct`, etc.).",
                },
            }
        elif engine == "yahoo":
            locale = {
                "safe_search": {"source": docs, "comment": "`safe_search` on Yahoo engine."},
            }

        FEATURE_META[slug] = {
            "snippet": {
                "source": docs,
                "comment": f"Organic results via SerpApi `engine={engine}`.",
            },
            "answer": {
                "source": docs,
                "comment": "Answer box when the engine JSON includes one (not explicitly requested).",
            },
            "news": {
                "source": docs,
                "comment": (
                    f"`search_type=news` → `engine={news}` on SerpApi."
                    if news
                    else "News via SerpApi where a dedicated news engine exists for this backend."
                ),
            },
            **locale,
        }
        PARTIAL_NOTES[slug] = {
            "answer": "Answer only when the SERP includes an answer box (not explicitly requested).",
        }


def _register_ai_matrix_meta() -> None:
    for entry in AI_MATRIX_PRODUCTS:
        slug = str(entry["slug"])
        MODE_META[slug] = {
            "values": list(entry["modes"]),  # type: ignore[arg-type]
            "source": str(entry["mode_source"]),
            "comment": str(entry["mode_comment"]),
        }
        feats: dict[str, dict[str, str]] = {}
        for key, triple in (entry.get("features") or {}).items():
            sup, source, comment = triple  # type: ignore[misc]
            feats[key] = {"source": source, "comment": comment}
            SUPPORT_OVERRIDE.setdefault(slug, {})[key] = sup
        if feats:
            FEATURE_META[slug] = feats


_register_ai_matrix_meta()
_register_serpapi_matrix_meta()


def links_for(slug: str) -> dict[str, str]:
    for entry in AI_MATRIX_PRODUCTS:
        if entry["slug"] == slug:
            return {"docs": str(entry["docs"]), "website": str(entry["website"])}
    if slug.startswith("serpapi_"):
        engine = slug.removeprefix("serpapi_")
        for entry in SERPAPI_MATRIX_ENGINES:
            if entry["engine"] == engine:
                return {"docs": entry["docs"], "website": entry["website"]}
    return LINKS.get(slug, {})


def mode_for(slug: str, docs: str, website: str, *, engine: str | None = None) -> dict:
    for entry in AI_MATRIX_PRODUCTS:
        if entry["slug"] == slug:
            return {
                "values": list(entry["modes"]),  # type: ignore[arg-type]
                "source_url": str(entry["mode_source"]),
                "comment": str(entry["mode_comment"]),
            }
    if engine:
        return {
            "values": ["balanced"],
            "source_url": docs or website,
            "comment": (
                f"Fixed SerpApi backend `engine={engine}` (set via anysearch `engine=\"{engine}\"` "
                f"with `provider=\"serpapi\"`). No separate fast/deep tier on this engine."
            ),
        }
    meta = MODE_META.get(slug)
    if meta:
        return {
            "values": meta["values"],
            "source_url": meta["source"],
            "comment": meta["comment"],
        }
    fallback = docs or website
    return {
        "values": ["balanced"],
        "source_url": fallback,
        "comment": "Standard search tier (no separate fast/deep API parameter documented).",
    }


def feature_entry(
    slug: str,
    key: str,
    support: str,
    docs: str,
    website: str,
    default_comment: str,
) -> dict:
    custom = FEATURE_META.get(slug, {}).get(key)
    if custom:
        return feat(support, custom["source"], custom["comment"])
    partial = PARTIAL_NOTES.get(slug, {}).get(key)
    comment = partial or default_comment
    return feat(support, docs or website, comment)


def feat(support: str, source_url: str, comment: str) -> dict:
    return {"support": support, "source_url": source_url, "comment": comment}


def string_val(
    value: str,
    source_url: str,
    comment: str,
    links: dict[str, str] | None = None,
) -> dict:
    result = {"value": value, "source_url": source_url, "comment": comment}
    if links:
        result["links"] = links
    return result


def list_val(values: list[str], source_url: str, comment: str) -> dict:
    return {"values": values, "source_url": source_url, "comment": comment}
