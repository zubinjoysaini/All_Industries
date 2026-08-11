# -*- coding: utf-8 -*-
"""
Dynamic prompt generation (Option B) — grounded in real search demand.

Flow:  SerpAPI Google Trends (top + rising) + Google Autocomplete  →  real
       trending keywords for the industry  →  Claude turns them into a
       benchmark of questions across the 6 AEO categories.

Industry/brand-agnostic: seeds, relevance tokens and industry wording are
passed in by the caller (from brand_config), so the same code runs for
flights, skincare, or anything else.
"""
import os, re, json, requests
import anthropic

CATEGORIES = ["Brand", "Trust", "Comparison", "Commercial", "Discovery", "Transactional"]


def _env(k):
    v = os.getenv(k)
    if not v:
        raise ValueError(f"{k} missing from .env")
    return v


def _is_relevant(kw, rel_tokens, block_tokens):
    """Keep only keywords about the industry — Google Trends related_queries
    falls back to generic daily trends for long-tail seeds, so we filter."""
    k = kw.lower()
    if any(b in k for b in (block_tokens or [])):
        return False
    return any(tok in k for tok in (rel_tokens or []))


def fetch_trending_keywords(seeds, serpapi_key, rel_tokens, block_tokens, num=20):
    """Real trending keywords for the seed terms in India (Trends + Autocomplete)."""
    keywords, seen = [], set()

    def add(kw, val, src):
        k = kw.strip()
        if k and k.lower() not in seen and _is_relevant(k, rel_tokens, block_tokens):
            seen.add(k.lower())
            keywords.append({"keyword": k, "trend_value": val, "source": src})

    for seed in seeds:
        try:
            r = requests.get("https://serpapi.com/search", params={
                "engine": "google_trends", "q": seed, "geo": "IN",
                "api_key": serpapi_key, "data_type": "RELATED_QUERIES"}, timeout=30)
            rq = r.json().get("related_queries", {})
            for item in rq.get("top", [])[:num]:
                v = item.get("value", 0)
                v = int(re.sub(r"[^\d]", "", str(v)) or "0")
                add(item.get("query", ""), v, "trends_top")
            for item in rq.get("rising", [])[:num]:
                v = item.get("value", 0)
                v = 5000 if "breakout" in str(v).lower() else int(re.sub(r"[^\d]", "", str(v)) or "100")
                add(item.get("query", ""), v, "trends_rising")
        except Exception as e:
            print(f"[trends] {seed}: {e}")

    for seed in seeds:
        for suffix in ["", " best", " cheapest", " for"]:
            try:
                r = requests.get("https://serpapi.com/search", params={
                    "engine": "google_autocomplete", "q": f"{seed}{suffix}",
                    "gl": "in", "hl": "en", "api_key": serpapi_key}, timeout=12)
                for sug in r.json().get("suggestions", []):
                    add(sug.get("value", ""), 50, "autocomplete")
            except Exception as e:
                print(f"[autocomplete] {seed}{suffix}: {e}")

    keywords.sort(key=lambda x: -x.get("trend_value", 0))
    return keywords[:num]


def generate_categorized_questions(keywords, brand, competitors, industry, per_cat=5):
    """STRUCTURED mode: balanced 6-category set (Brand/Trust/Comparison name the brand)."""
    kw_block = "\n".join(f"  - {k['keyword']} (score {k.get('trend_value','?')}, {k['source']})"
                         for k in keywords)
    comp = ", ".join(competitors)
    prompt = f"""You are an expert in Indian consumer search behaviour and Answer Engine Optimization.

These are REAL trending {industry} search keywords in India right now (Google Trends + Autocomplete):
{kw_block}

Brand under study: {brand}. Competitors: {comp}.

Create a benchmark of questions real Indians would ask an AI assistant (ChatGPT/Gemini/Claude/Perplexity), grounded in the keywords above where relevant. Organise into EXACTLY these 6 categories with {per_cat} questions each:

- "Brand": questions ABOUT {brand} specifically (what it is, its products, who founded it).
- "Trust": is {brand} safe / genuine / effective / worth it.
- "Comparison": {brand} vs a named competitor (use the competitor list).
- "Commercial": GENERIC "best / most effective / value-for-money {industry}" style (do NOT name {brand}).
- "Discovery": GENERIC "best {industry} brands in India" discovery style (do NOT name {brand}).
- "Transactional": GENERIC specific product/concern intent grounded in the keywords (do NOT name {brand}).

Rules: Commercial/Discovery/Transactional must be brand-neutral so brand visibility is measured organically. Ground questions in the trending keywords where natural. Keep them natural and India-specific.

Return ONLY JSON: {{"Brand":[...],"Trust":[...],"Comparison":[...],"Commercial":[...],"Discovery":[...],"Transactional":[...]}}"""
    return _call_and_parse_dict(prompt)


def generate_organic_questions(keywords, brand, competitors, industry, n=30):
    """ORGANIC mode: questions generated PURELY from the keywords, NO brand forced."""
    kw_block = "\n".join(f"  - {k['keyword']} (score {k.get('trend_value','?')}, {k['source']})"
                         for k in keywords)
    prompt = f"""You are an expert in Indian consumer search behaviour and Answer Engine Optimization.

These are REAL trending {industry} search keywords in India right now (Google Trends + Autocomplete):
{kw_block}

Task: Generate {n} natural, DISTINCT questions that real Indians would ask an AI assistant (ChatGPT/Gemini/Claude/Perplexity), grounded in the keywords above.

Critical rules:
- Do NOT force any brand into the questions. Only mention a specific brand if the KEYWORD itself contains that brand name.
- These should reflect genuine, generic user demand — the goal is to measure which brands surface ORGANICALLY in the answers, so the questions must be brand-neutral.
- Vary the intent naturally (what/how info, "best/most effective product", comparisons of generic options, specific product/concern queries).
- Keep them India-specific and realistic.

Classify EACH question into exactly one category:
- Brand: about a specific named company/brand
- Trust: safety/effectiveness/legitimacy/worth of a product or brand
- Comparison: comparing options/products/brands
- Commercial: "best/most effective/value" product intent
- Discovery: "best brands/products" discovery intent
- Transactional: specific product/concern/ingredient buying intent

Return ONLY a JSON array: [{{"question": "...", "category": "Commercial"}}, ...]. No markdown."""
    c = anthropic.Anthropic(api_key=_env("ANTHROPIC_API_KEY"))
    m = c.messages.create(model="claude-sonnet-4-6", max_tokens=2000,
                          messages=[{"role": "user", "content": prompt}])
    raw = re.sub(r"```json|```", "", m.content[0].text.strip()).strip()
    match = re.search(r"\[.*\]", raw, re.DOTALL)
    items = json.loads(match.group(0)) if match else []
    out, seen = {}, set()
    for it in items:
        if not isinstance(it, dict):
            continue
        q = (it.get("question") or "").strip()
        cat = (it.get("category") or "").strip().title()
        if not q or q.lower() in seen:
            continue
        if cat not in CATEGORIES:
            cat = "Discovery"
        seen.add(q.lower())
        out.setdefault(cat, []).append(q)
    return out


def _call_and_parse_dict(prompt):
    c = anthropic.Anthropic(api_key=_env("ANTHROPIC_API_KEY"))
    m = c.messages.create(model="claude-sonnet-4-6", max_tokens=1500,
                          messages=[{"role": "user", "content": prompt}])
    raw = re.sub(r"```json|```", "", m.content[0].text.strip()).strip()
    match = re.search(r"\{.*\}", raw, re.DOTALL)
    data = json.loads(match.group(0)) if match else {}
    out = {}
    for cat in CATEGORIES:
        qs = [q for q in data.get(cat, []) if isinstance(q, str) and q.strip()]
        if qs:
            out[cat] = qs
    return out


def build_dynamic_prompts(brand, competitors, industry, seeds, rel_tokens, block_tokens,
                          serpapi_key=None, per_cat=5, mode="structured"):
    """Top-level: returns (prompts_dict, keywords_used)."""
    serpapi_key = serpapi_key or _env("SERPAPI_KEY")
    keywords = fetch_trending_keywords(seeds, serpapi_key, rel_tokens, block_tokens)
    if mode == "organic":
        prompts = generate_organic_questions(keywords, brand, competitors, industry, n=per_cat * 6)
    else:
        prompts = generate_categorized_questions(keywords, brand, competitors, industry, per_cat)
    return prompts, keywords


if __name__ == "__main__":
    from dotenv import load_dotenv
    import brand_config
    load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))
    cfg = brand_config.get_config()
    comp = [b for b in cfg["brands"] if b != cfg["primary"]]
    p, kw = build_dynamic_prompts(cfg["primary"], comp, cfg["industry"], cfg["seeds"],
                                  cfg["rel_tokens"], cfg["block_tokens"], mode="organic")
    print(f"brand={cfg['primary']}  keywords={len(kw)}")
    for k in kw:
        print("  kw:", k["keyword"])
    for cat, qs in p.items():
        print(f"\n{cat} ({len(qs)}):")
        for q in qs:
            print("  -", q)
