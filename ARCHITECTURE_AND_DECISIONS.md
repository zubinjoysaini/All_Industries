# AEO Console — Code Map & Decision Log

Accurate, from-the-source map of how the code works and **why** each design choice was made. No guesses — every claim below corresponds to actual code in the files named.

---

## 1. Files and what each one is

| File | Role |
|---|---|
| `ixigo_aeo_v2.py` | The whole Streamlit app: CSS, constants, API callers, analysis passes, metric computation, all 9 tab renderers, the data runner, the sidebar, and the main render loop. *(Name is legacy — it now runs any brand.)* |
| `brand_config.py` | Per-brand configuration (brand, competitors, industry wording, Trends seeds, keyword filter, facts, initiatives, ref-domains, data file, and — for ixigo only — the fixed benchmark prompts). Selected by env `AEO_BRAND`. |
| `dynamic_prompts.py` | Generates prompts from live Google Trends demand (SerpAPI) — two modes: `structured` and `organic`. Industry-agnostic; all industry specifics are passed in. |
| `run_headless.py` | CLI to run an analysis without the UI, thread-parallel. Writes into the brand's data file. |
| `<brand>_aeo_data.json` | Saved runs for that brand (ixigo / conscious_chemist / skin_inspired each have their own). |
| `deploy/vps_deploy*.sh` | Isolated VPS deploy scripts (one per brand). |

**Brand selection:** `brand_config.get_config()` reads env `AEO_BRAND` (default `"ixigo"`). `ixigo_aeo_v2.py` calls it once at import → `CFG`, and derives `PRIMARY`, `BRANDS`, `FACTS`, `INDUSTRY`, `DATA_FILE`, `FIXED_PROMPTS`, `HAS_FIXED` from it. **Nothing brand-specific is hardcoded in the app anymore** (this was the fix for the flight-content leak — see §4).

---

## 2. The data pipeline (how a run is produced)

Both the UI "Start Analysis" button (`run_analysis`) and `run_headless.py` do the same thing:

```
1. Choose prompts
     • Fixed benchmark  → CFG["fixed_prompts"]  (ixigo only)
     • Dynamic          → dynamic_prompts.build_dynamic_prompts(...)
                          = SerpAPI Google Trends + Autocomplete
                            → keywords (filtered to the industry via CFG rel_tokens/block_tokens)
                            → Claude writes questions:
                                structured = 6 categories, brand named in 3 of them
                                organic    = all from keywords, NO brand forced, then classified
2. For each (question × engine) cell, in parallel (ThreadPoolExecutor):
     • fetch_answer(engine, q)            → the raw AI answer
     • detect_brand_mentions(ans)         → which tracked brands appear (Claude Haiku)
     • analyze_rec_position(ans)          → who is recommended + at what rank (Haiku)
     • extract_sources(ans, engine)       → cited domains/URLs (Haiku)
     • check_accuracy(ans, q)             → fact-check PRIMARY claims vs CFG["facts"] (Haiku)
3. synth_content_fit(...)                 → per-category content pattern/gap (Haiku)
4. Save the run dict into CFG["data_file"]
```

**Engines** (`ENGINES` in `ixigo_aeo_v2.py`): ChatGPT `gpt-4o`, Gemini `gemini-2.5-flash`, Perplexity `sonar`, Claude `claude-sonnet-4-6`. **All analysis passes** use `claude-haiku-4-5` (`_haiku()`).

A saved **run** stores: `answers`, `brand_mentions`, `recommendations`, `sources`, `accuracy`, `content_fit`, `prompts_used`, `prompt_source`, `trend_keywords`, `engines_used`, `label`.

---

## 3. From a run to the dashboard numbers (`compute_metrics`)

The dashboard makes **no API calls**. On every render it calls `compute_metrics(run, primary)` — pure computation — which produces everything the tabs show. Key derivations:

- **Category structure** comes from `run["prompts_used"]` (`cat_to_qs`, `q_to_cat`) — so the Coverage tab and examples reflect *this run's* questions, for any industry.
- **KPIs:** appears / recommended / cited / mentioned-not-recommended, each = matching (engine,question) slots ÷ (questions × engines). Brand-name spelling variants merged by `canon_brand()`.
- **SOV** = a brand's recommendation count ÷ all brands' recommendation count.
- **Position** = distribution + mean of the ranks Haiku assigned.
- **Coverage score** per category = `appear×0.4 + recommended×0.4 + cited×0.2`, normalised. Examples = the run's own first 2 questions in that category.
- **Battle cards** = per question, the best-ranked competitor when PRIMARY is absent or ranked worse.
- **faq_suggestions / compare_brands / citations / source influence** — all derived from the run.
- The `primary` argument = the sidebar "Focus brand", so the whole dashboard can re-pivot to any tracked brand without re-running.

---

## 4. The flight-content-leak bug and its fix (what you reported)

**What happened:** when the app was made multi-brand, the *data* was parameterised but six pieces of **rendered text were still hardcoded to flights/ixigo**, so they showed on every brand:

| Leak (was) | Fix (now) |
|---|---|
| Coverage tab "e.g." examples came from `CATEGORY_EXAMPLES` (flight strings). Category names collided with its keys, so the `qs[:2]` fallback never fired. | Coverage examples are now always the run's own questions (`examples = qs[:2]`). `CATEGORY_EXAMPLES` deleted. |
| Actions tab initiatives were a hardcoded flight `TEMPLATES` dict ("route-pair pages", "best flight app", "r/IndiaTravel"). | Initiatives come from `CFG["initiatives"]` — flight templates for ixigo, skincare templates for the skincare brands. |
| Content-fit "FAQs that should be created" pulled from `ALL_PROMPTS` (flight questions). | Now uses `m["faq_suggestions"]` — the run's own Trust/Comparison/Commercial questions. |
| Citations subtitle said "when discussing flight booking". | Now uses `{INDUSTRY}` from config. |
| "Missing citations" used `ref_domains` incl. `tripadvisor.com`. | Now `CFG["ref_domains"]` (skincare → nykaa/reddit/youtube/quora…). |
| `compare_brands` / initiative rival fallback hardcoded "MakeMyTrip / Cleartrip". | Now generic: primary + top competitors from `BRANDS`. |
| "Fixed benchmark" mode would serve ixigo's flight questions to any brand. | The radio only offers "Fixed benchmark" when `HAS_FIXED` (ixigo). Skincare brands are dynamic-only. |

**Verification:** an automated audit (`streamlit.testing` AppTest) renders all 9 tabs for `skin_inspired` and scans the output for any of {flight, ixigo, MakeMyTrip, Delhi, travel, tripadvisor, …} → **zero hits**. ixigo re-tested → unchanged.

---

## 5. Decision log — why each choice was made

| Decision | Why |
|---|---|
| **Config-driven multi-brand** (`brand_config.py` + `AEO_BRAND`) rather than copying the app per brand | One codebase, one place to add a brand; avoids drift. Each brand gets its own data file so runs never mix. |
| **Separate data file per brand** | Keeps ixigo / Conscious Chemist / SkinInspired runs isolated and independently deployable. |
| **`canon_brand()` name normaliser** | The Haiku passes return case/spacing variants (e.g. `ixigo`/`Ixigo`/`IXIGO`); without merging them the brand's own visibility was undercounted. |
| **Two dynamic modes (structured vs organic)** | Structured forces the brand into half the questions (flatters it, tests brand-query coverage). Organic forces nothing (true, honest "do engines mention us on real demand?"). We use **organic** as the headline for the skincare brands. |
| **Keyword relevance filter** (`rel_tokens`/`block_tokens`) | Google Trends `related_queries` returns generic daily trends for long-tail seeds; the filter keeps only industry-relevant keywords so the grounding is honest. |
| **Analysis done by Claude Haiku, thread-parallel** | Haiku is cheap/fast for structured JSON extraction; parallelism turns a ~20-min sequential run into ~3 min. |
| **Dashboard computes metrics live (no stored metrics)** | Lets the "Focus brand" selector re-pivot instantly and keeps saved runs small (just raw answers + analysis). |
| **Included market-leaders as competitors** for the skincare brands | Organic answers are dominated by Minimalist/Dot & Key/Derma Co; excluding them would make the primary brand look artificially strong. Trimmable in `brand_config.py`. |
| **`AEO_DEMO_MODE` (view-only) on deploys** | The run button is now fast, so a public visitor could otherwise run up API cost; demo mode hides the run controls. |
| **Cloudflare quick-tunnel, no `--protocol http2`** | Isolated outbound access with no firewall/web-server changes; http2 was tried and broke the tunnel on this VPS, so it was reverted. (Trade-off: the free URL changes on each restart.) |
| **Isolated deploy per brand** (`/opt/aeo-<x>`, own services/port, shared `.env`+venv) | Multiple brand dashboards coexist on one box without conflict; shared `.env`/venv avoids duplicate keys and disk. |

---

## 6. How to add another brand (the whole process)

1. Add a config block to `CONFIGS` in `brand_config.py` (primary, brands, industry, seeds, rel_tokens, block_tokens, facts, initiatives, ref_domains, data_file, emoji/label). Reuse `_SKINCARE_*` templates or add new ones.
2. Add name aliases to `_ALIASES` in `ixigo_aeo_v2.py` if the brand/competitors have spelling variants.
3. Run: `AEO_BRAND=<key> .venv/bin/python run_headless.py --dynamic --mode organic --engines "ChatGPT,Gemini,Claude,Perplexity" --label "..."`
4. View: `AEO_BRAND=<key> .venv/bin/streamlit run ixigo_aeo_v2.py`
5. Deploy: copy `deploy/vps_deploy_conscious_chemist.sh` → swap names/port/`AEO_BRAND`.

No app code changes needed — that's the point of the config split.

*Last updated after fixing the industry-leak bug across all tabs.*
