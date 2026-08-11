# ixigo AEO Console — Data Sources & Provenance Report

**App:** `All_Industries/ixigo_aeo_v2.py`  ·  **Data store:** `All_Industries/ixigo_aeo_data.json`
**Purpose of this doc:** for every number shown on the dashboard, explain *where it comes from* — which API produced it, which function computes it, and whether it is **real data**, a **derived calculation**, or an **illustrative/heuristic placeholder**.

---

## 1. How the data is produced — the two-stage pipeline

Everything on the dashboard traces back to **one run**: 30 fixed prompts asked to 4 AI engines (= 120 answers), then each answer analysed by Claude Haiku. A run is executed either by the sidebar **"Start Analysis"** button (`run_analysis()`) or headless via `run_headless.py`. Both call the exact same functions below and save the result into `ixigo_aeo_data.json`. The dashboard itself makes **no API calls** — it only reads that JSON and computes metrics from it (`compute_metrics()`).

### Stage 1 — Collect answers  ·  `fetch_answer(engine, question)`
For each of the 30 prompts, one live API call is made to each engine:

| Engine (label) | Provider API | Endpoint / SDK | Model | max_tokens |
|---|---|---|---|---|
| **ChatGPT** | OpenAI | `chat.completions.create` | `gpt-4o` | 500 |
| **Gemini** | Google | `google.genai` `generate_content` | `gemini-2.5-flash` | (default) |
| **Perplexity** | Perplexity | OpenAI-compatible client, `base_url=https://api.perplexity.ai` | `sonar` | 500 |
| **Claude** | Anthropic | `messages.create` | `claude-sonnet-4-6` | 500 |

Keys come from `.env`: `OPENAI_API_KEY`, `GEMINI_API_KEY`, `PERPLEXITY_API_KEY`, `ANTHROPIC_API_KEY`.
The raw text of every answer is stored verbatim in `run["answers"]` keyed by `"<engine>||<question>"`.
→ **120 answer API calls per full run.**

### Stage 2 — Analyse each answer  ·  Claude Haiku (`claude-haiku-4-5-20251001`)
Every answer is passed through up to **four** separate Haiku calls (`_haiku()` helper, `ANTHROPIC_API_KEY`). Each call sends the answer text + a strict "return JSON only" instruction:

| Function | What it asks Haiku | Output stored in | Feeds dashboard |
|---|---|---|---|
| `detect_brand_mentions(ans)` | Which of the 8 tracked brands appear as companies, and how many times | `run["brand_mentions"]` `{eng\|\|q\|\|brand: count}` | Appearance %, appearance-vs-competitors |
| `analyze_rec_position(ans)` | For each brand: is it *recommended*? what *position* (1st/2nd…)? a short *context quote* | `run["recommendations"]` `{eng\|\|q\|\|brand: {recommended,position,context}}` | Recommended %, SOV, Position, Battle Cards |
| `extract_sources(ans, engine)` | Extract any URLs / citations → `{domain,url,title}` | `run["sources"]` `{eng\|\|q: [...]}` | Citations, Source influence, Cited % |
| `check_accuracy(ans, question)` | *(only if "ixigo" appears in the answer)* fact-check each ixigo claim vs ground truth → verdict `correct/incorrect/outdated/missing/hallucination` | `run["accuracy"]` `[{claim,verdict,detail,engine,question}]` | Answer accuracy, Hallucination report |

Plus one pass per category at the end:

| Function | What it asks Haiku | Output | Feeds |
|---|---|---|---|
| `synth_content_fit(answers_by_cat)` | Per category (6), what content pattern is cited and what gap exists on ixigo.com | `run["content_fit"]` `[{category,pattern,gap}]` | Content-answer fit |

→ roughly **~400–480 Haiku analysis calls per full run** (4 per answer, minus accuracy skips, plus 6 content-fit).

> **Important — the accuracy fact-check compares against a *hard-coded* ground truth**, the `IXIGO_FACTS` constant in the code (founded 2007, IPO 2024, IRCTC partner, etc.). Haiku judges the model's claims against *that* text. So "accuracy" = "agrees with our stored facts," only as correct as `IXIGO_FACTS` is kept up to date.

---

## 2. Data provenance legend

- 🟢 **REAL** — comes directly from a live API call (an engine answer, or Haiku's analysis of it).
- 🔵 **DERIVED** — pure arithmetic in `compute_metrics()` over the REAL data. No API call; deterministic given the run.
- 🟠 **HEURISTIC / HARD-CODED** — an illustrative value, label, or estimate written into the code, **not** measured from the data. These are placeholders that make the dashboard feel complete; treat them as directional, not factual.

---

## 3. Per-tab, per-datapoint sources

### Tab: Visibility & SOV (`tab_overview`)
| Datapoint | Provenance | Exactly how |
|---|---|---|
| **Appears in prompts %** | 🔵 DERIVED from 🟢 `brand_mentions` + `recommendations` | # unique (engine,prompt) where ixigo appears ÷ total (prompts×engines). Brand names normalised via `canon_brand()`. |
| **Recommended %** | 🔵 DERIVED from 🟢 `recommendations` | # (engine,prompt) where Haiku marked ixigo `recommended:true` ÷ total. |
| **Cited (ixigo.com) %** | 🔵 DERIVED from 🟢 `sources` | # (engine,prompt) whose extracted source domains include "ixigo" ÷ total. |
| **Mentioned, not recommended %** | 🔵 DERIVED | `appears% − recommended%`. |
| **Appearance rate vs competitor set** | 🔵 DERIVED from 🟢 `brand_mentions` | Same appearance calc, per brand, for all 8 tracked brands. |
| **AI share of voice** | 🔵 DERIVED from 🟢 `recommendations` | Each brand's recommended count ÷ total recommended count across all brands. |

### Tab: Position (`tab_position`)
| Datapoint | Provenance | How |
|---|---|---|
| **Position distribution (1st/2nd/3rd/4th+)** | 🔵 DERIVED from 🟢 `recommendations` | Counts of `position` values per brand (ixigo, MakeMyTrip, Cleartrip). |
| **Average recommendation rank** | 🔵 DERIVED from 🟢 `recommendations` | Mean of `position` per tracked brand (only brands in the tracked list). |
| "Most upside is converting 2nd→1st" note | 🟠 HEURISTIC | Fixed narrative text. |

### Tab: Citations (`tab_citations`)
| Datapoint | Provenance | How |
|---|---|---|
| **Citation share by domain** (domain, cites, share%) | 🟢 REAL + 🔵 DERIVED | Domains come from Haiku `extract_sources`; frequency & share are counted/normalised. |
| **Missing citations to acquire** | 🟠 HEURISTIC | Checks a **hard-coded** reference list `["wikipedia.org","reddit.com","tripadvisor.com","ndtv.com","economictimes.com"]` and lists any not seen in this run. |

> ⚠️ **Citation data is thin (~17 of 120 answers).** Only Perplexity reliably returns URLs; GPT-4o / Gemini / Claude usually answer without citations. So Citations/Source-influence are the least dense tabs. This is a property of the engines, not a bug.

### Tab: Answer accuracy (`tab_accuracy`)
| Datapoint | Provenance | How |
|---|---|---|
| **Individual claim cards** (claim, verdict, detail, engine, question) | 🟢 REAL | Directly from Haiku `check_accuracy`, judged against `IXIGO_FACTS`. |
| **Hallucination report — Type & Freq** | 🔵 DERIVED from 🟢 accuracy | Counts of each verdict type; "models affected" = engines that produced them. |
| **Hallucination report — "Source causing error" column** | 🟠 HEURISTIC | **Hard-coded** mapping `hall_map` (e.g. incorrect → "Outdated third-party blog"). This is an *illustrative attribution*, NOT a measured source. |

### Tab: Prompt coverage (`tab_coverage`)
| Datapoint | Provenance | How |
|---|---|---|
| **Score per category (radar + bars)** | 🔵 DERIVED from 🟢 data | Per category: `appear×0.4 + recommended×0.4 + cited×0.2`, normalised to 0–100. |
| **Example prompt under each category** | 🟠 HARD-CODED | `CATEGORY_EXAMPLES` constant. |
| **Low-visibility gap pills** | 🔵 DERIVED | Categories scoring < 35. |

### Tab: Content-answer fit (`tab_content_fit`)
| Datapoint | Provenance | How |
|---|---|---|
| **Pattern cited / Gap on ixigo.com** | 🟢 REAL | Haiku `synth_content_fit`, one pass per category over real answers. |
| **FAQs that should be created** | 🔵 DERIVED | Pulled from the Trust/Comparison prompts in the fixed prompt list. |

### Tab: Source influence (`tab_influence`)
| Datapoint | Provenance | How |
|---|---|---|
| **Domain influence ranking + weight** | 🟢 REAL + 🔵 DERIVED | Same extracted-source domains, ranked by frequency. |
| **"note" text per domain** | 🟠 HEURISTIC | Fixed "Primary brand…/Competitor or reference source" label. |

### Tab: Actionable insights (`tab_actions`)
| Datapoint | Provenance | How |
|---|---|---|
| **Recommended initiatives — which & ordering** | 🔵 DERIVED from 🟢 coverage | Initiatives target the weakest categories from *this* run (sorted by coverage score). |
| **Initiative titles / effort / confidence** | 🟠 HARD-CODED | From the `TEMPLATES` map per category. |
| **Initiative "lift %"** | 🟠 HEURISTIC | Formula `(70 − category_score)/4`, capped. An estimate, not a forecast. |
| **Battle Cards — which prompts, winner, ixigo position** | 🟢 REAL + 🔵 DERIVED | From `recommendations`: per prompt, the best-ranked competitor vs ixigo's rank/absence. |
| **Battle Cards — "reason" text & influencing domains** | 🟢 REAL (domains) + 🔵 DERIVED (phrasing) | Domains from `sources`; sentence assembled from the real counts. |
| **Battle Cards — "lift %"** | 🟠 HEURISTIC | Formula based on how many engines the competitor wins on. |

### Global chrome
| Element | Provenance |
|---|---|
| "live · refreshed today" badge | 🟠 Static label |
| KPI delta arrows (▲/▼ vs previous) | 🔵 DERIVED — only appear when ≥2 saved runs exist to compare |
| Footer "120/120 answers collected", timestamp, engines | 🟢 REAL — from the run metadata |

---

## 4. Summary — what to say vs what to caveat in the demo

**Genuinely measured (🟢/🔵) — safe to present as real:**
- Visibility %, Recommended %, Share of Voice, per-competitor appearance
- Position distribution & average rank
- Prompt-coverage scores and gaps
- Accuracy verdicts / hallucination counts (against our stored facts)
- Battle Cards (which prompts ixigo loses, to whom, on how many engines)
- Content-fit patterns & gaps
- Citation domains & shares (thin — Perplexity-dominated)

**Illustrative placeholders (🟠) — describe as "indicative", or replace with real analysis before a formal deliverable:**
- Hallucination "source causing error" column (hard-coded mapping)
- "Missing citations" reference list (hard-coded domains)
- Initiative titles/effort/confidence and all **lift %** numbers (templates + heuristic estimates)
- Source-influence "note" text; various narrative sentences

**Single biggest dependency:** the accuracy tab is only as trustworthy as the hard-coded `IXIGO_FACTS` block — keep it current.

---
*Generated for the ixigo AEO demo. Data reflects the run stored in `ixigo_aeo_data.json` (label shown in the sidebar).*
