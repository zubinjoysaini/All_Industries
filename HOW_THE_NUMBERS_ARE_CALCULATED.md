# How the Numbers Are Calculated — ixigo AEO Console

*Methodology + worked examples, using the current run:* **"ixigo AEO · Dynamic Jul 16"**
*Prompt source:* **dynamic — generated from live Google Trends demand**

This document shows, for every headline number on the dashboard, the exact formula and how we got from raw AI answers to the figure shown. Read alongside `DATA_SOURCES_REPORT.md` (which labels each number real vs illustrative) and `QUESTIONS_AND_ANSWERS.md` (the raw answers).

---

## Step 0 — The data we start from

- **30 questions** (this run: generated from real trending keywords such as *"best website for flight booking"*, *"flight booking apps"*, *"india air ticket refund dgca"*, *"emirates flight status"*).
- Asked to **4 engines** → **120 answers** (ChatGPT 30, Gemini 30, Claude 30, Perplexity 30).
- Each answer analysed by **Claude Haiku**, which returns structured facts:
  - which brands appear, whether each is **recommended** and at what **position**, any **source domains** cited, and **accuracy verdicts** on ixigo claims.

The denominator for the percentages is **prompt-slots = 30 questions × 4 engines = 120.**

---

## 1. The four headline KPIs (Visibility & SOV tab)

| KPI | Formula | This run |
|---|---|---|
| **Appears in prompts** | (prompt-slots where ixigo appears at all) ÷ 120 | **75%**  ≈ 90 of 120 |
| **Recommended** | (prompt-slots where Haiku marked ixigo *recommended = true*) ÷ 120 | **57%**  ≈ 68 of 120 |
| **Cited (ixigo.com)** | (prompt-slots whose cited source domains include "ixigo") ÷ 120 | **7%** |
| **Mentioned, not recommended** | Appears − Recommended | **18%** (75 − 57) |

**Worked example — "Appears in prompts = 75%":** across the 120 (engine × question) answers, Haiku detected the ixigo brand in ~90 of them. 90 ÷ 120 = 0.75 → **75%**. "Recommended" is stricter: ixigo had to be *actively endorsed* (not just named) — that happened in ~68, → **57%**.

---

## 2. Share of Voice (SOV)

**Formula:** each brand's SOV = (times that brand was *recommended*) ÷ (total recommendations across **all** brands).

This run (recommendation share):

| Brand | SOV |
|---|---|
| **ixigo** | **24%** ← leads |
| MakeMyTrip | 16% |
| Goibibo | 13% |
| EaseMyTrip | 11% |
| Cleartrip | 10% |
| Skyscanner | 10% |
| Google Flights | 9% |
| Yatra | 7% |

So of every 100 brand-recommendations the AIs made, 24 were ixigo — more than any competitor.

---

## 3. Appearance vs. competitor set

Same as the "Appears" KPI, computed per brand: (slots where brand X appears) ÷ 120. Bars are sorted; ixigo is highlighted. (Brand-name spellings like *ixigo/Ixigo/IXIGO* are merged first via `canon_brand`, so we don't undercount.)

---

## 4. Position (Position tab)

- **Position distribution:** for the focus brand + its two strongest rivals, count how many recommendations landed at rank 1st / 2nd / 3rd / 4th+.
- **Average recommendation rank:** mean of the position numbers Haiku assigned, per brand. **Lower = better.**

This run: MakeMyTrip **2.1**, Google Flights **2.1**, **ixigo 2.4**, Skyscanner 2.5, Goibibo 3.0… So when ixigo *is* recommended, it sits around rank 2.4 on average — the upside is converting those 2nd/3rd placements into 1st.

---

## 5. Prompt coverage score (Coverage tab)

**Formula (per category):**
`score = (appearances × 0.4 + recommendations × 0.4 + citations × 0.2) ÷ (questions_in_category × engines) × 100`

i.e. appearing and being recommended each count 40%, being cited 20%.

This run:

| Category | Score |
|---|---|
| Comparison | 81 |
| Discovery | 71 |
| Brand | 62 |
| Trust | 51 |
| Commercial | 51 |
| **Transactional** | **10** ← weakest |

**Reading it:** ixigo dominates comparison/discovery questions but is nearly absent on **Transactional** (specific route/price queries like *"cheapest Delhi–Mumbai flight"*) — the high-purchase-intent moment.

---

## 6. Citations & Source influence

- **Citation share:** count each source domain across all answers; share = domain_count ÷ total_citations.
- This run top domains: google.com (12), skyscanner.com (10), kayak.com (10), makemytrip.com (10), **ixigo.com (8)**, cleartrip.com (8).
- **Source influence** ranks the same domains by how often they're cited.
- ⚠️ Only **Perplexity** reliably returns source URLs, so citation counts lean on Perplexity's answers. (In this run Perplexity ran fully, so citations are richer than the earlier Perplexity-limited runs.)

---

## 7. Answer accuracy & hallucinations (Accuracy tab)

- For each answer mentioning ixigo, Haiku fact-checks each claim against a stored ground-truth (`IXIGO_FACTS`) and returns a verdict: **correct / incorrect / outdated / missing / hallucination**.
- The **Hallucination report** tallies each verdict type and lists which engines produced them.
- ⚠️ The **"source causing error"** column is an *illustrative* label, not a measured source (see `DATA_SOURCES_REPORT.md`).

---

## 8. Battle Cards (Actionable tab)

For each question, we aggregate every brand's recommendation position across the 4 engines, then:
1. Find the **winning competitor** (best average rank, most engines).
2. If ixigo is **absent** or ranks **worse** than that winner → it becomes a Battle Card.
3. We attach the **reason** (who won, on how many engines) and the **influencing source domains** for that question.

This run produced **14 Battle Cards** — the exact questions where competitors beat ixigo, ranked with ixigo-absent cases first. These are the concrete "fix these" list.

> **Lift %** on battle cards and initiatives is a **heuristic estimate**, not a forecast.

---

## 9. What's real vs illustrative (one-line reminder)

**Real/derived (safe to present):** all KPIs, SOV, appearance, position, coverage, citation shares, accuracy verdicts, battle-card selection.
**Illustrative (caveat these):** "source causing error" labels, "missing citations" reference list, all "lift %" numbers.

---

## 10. Reproducibility note

Because AI answers vary between runs, exact figures shift slightly each time. **Dynamic** runs also change the *questions* (fresh from Trends), so compare dynamic runs qualitatively; use the **fixed benchmark** prompt set when you need strict run-to-run number comparability.

*Numbers above are from the run stored in `ixigo_aeo_data.json` labelled "ixigo AEO · Dynamic Jul 16".*
