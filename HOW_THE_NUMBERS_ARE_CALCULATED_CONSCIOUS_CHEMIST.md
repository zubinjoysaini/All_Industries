# How the Numbers Are Calculated — Conscious Chemist (ORGANIC)

*Run:* **"Conscious Chemist · Organic Jul 31"**
*Prompt source:* **dynamic · organic (Google Trends)** — 30 questions generated purely from real trending skincare keywords, **no brand forced in (0 of 30 name Conscious Chemist).**

Read alongside `QUESTIONS_AND_ANSWERS_CONSCIOUS_CHEMIST.md` (the raw answers) and `DATA_SOURCES_REPORT.md` (real vs illustrative). Same methodology as the ixigo reports, applied to skincare.

---

## What was measured
Every question came from actual Google Trends / Autocomplete skincare demand in India — e.g. *"best vitamin C serum in India for brightening"*, *"best sunscreen for humid Indian weather SPF 50"*, *"best retinol serums for beginners"*, *"which niacinamide serum for oily acne-prone skin"*. The brand is never inserted, so whether **Conscious Chemist** appears is fully organic.

**Tracked brands:** Conscious Chemist (primary) + Minimalist, The Derma Co, Deconstruct, Dot & Key, Foxtale, Cosiq, Suroskie.
**Denominator:** 30 questions × 4 engines = **120 answer-slots.**

---

## 1. Headline KPIs (the sobering picture)

| KPI | Formula | Conscious Chemist |
|---|---|---|
| Appears in prompts | slots where CC appears ÷ 120 | **4%** |
| Recommended | slots where CC recommended ÷ 120 | **1%** |
| Cited (own site) | slots citing consciouschemist.com ÷ 120 | **0%** |
| Mentioned, not recommended | appears − recommended | **3%** |

On the questions people actually search, **Conscious Chemist is effectively invisible** in AI answers — it shows up in ~1 of every 25 answers and is almost never the recommendation.

---

## 2. Share of Voice — who the AI engines actually recommend

SOV = (times a brand is recommended) ÷ (total recommendations across all tracked brands).

| Brand | SOV |
|---|---|
| **Minimalist** | **40%** |
| **Dot & Key** | **36%** |
| Foxtale | 11% |
| The Derma Co | 8% |
| Deconstruct | 4% |
| **Conscious Chemist** | **1% (last)** |

**Key finding:** Minimalist and Dot & Key together own **~76%** of AI recommendation share in Indian skincare. Even Conscious Chemist's direct competitor **Deconstruct (4%) outranks it**, and Cosiq / Suroskie are similarly tiny (3% appearance each).

---

## 3. Appearance vs. competitor set
Minimalist 26% · Dot & Key 25% · Foxtale 10% · The Derma Co 8% · Deconstruct 6% · **Conscious Chemist 4%** · Cosiq 3% · Suroskie 3%.

---

## 4. Average recommendation rank
Minimalist 1.4 · Foxtale 2.0 · Deconstruct 2.0 · Dot & Key 2.6 · The Derma Co 4.0. **Conscious Chemist does not appear** — it was never recommended with a rank position in this run.

---

## 5. Prompt coverage score
`score = (appear×0.4 + recommended×0.4 + cited×0.2) ÷ (questions × engines) × 100`

Discovery 6 · Comparison 2 · Transactional 2 · Commercial 0 · Trust 0 · Brand 0. **Near-zero everywhere** — Conscious Chemist has essentially no organic AEO footprint across all skincare query types.

---

## 6. Citations & Source influence
Citation data is **very thin** this run (7 domains, each cited once: nykaa.com, amazon.in, minimalist.co.in, myntra.com, sephora.in…). Skincare answers from these engines rarely returned source URLs, and Conscious Chemist's own site was **not cited at all**. Treat Citations/Influence as low-signal for this run.

---

## 7. Answer accuracy
Only **3 accuracy checks** — because almost no organic answers mention Conscious Chemist, there are barely any CC claims to fact-check. (Ground-truth = the Conscious Chemist facts in `brand_config.py`.)

---

## 8. Battle Cards — where the demand goes instead
**15 battle cards, all Conscious-Chemist-absent.** The exact high-demand questions and who wins them:
- *"Best niacinamide serum for oily, acne-prone skin"* → **Minimalist**
- *"Best vitamin C serum in India for brightening"* → **Minimalist**
- *"Is the Foxtale Gluta Vitamin C Serum worth buying?"* → **Foxtale**
- *"Best anti-ageing serums under ₹2000"* → **Minimalist**
- *"Best sunscreen for humid Indian weather SPF 50"* → **Re'equil**
- *"How does Dot & Key Super Bright Sunscreen compare…"* → **Dot & Key**

These are the concrete "AI sends this demand to competitors, never to us" list.

---

## 9. The one-line story for the pitch
**On real skincare search demand, AI engines almost never mention Conscious Chemist (4% appearance, 1% share of voice, last place). Minimalist and Dot & Key dominate. The brand has essentially no Answer-Engine footprint — a large, quantified gap and a clear opportunity.**

---

## Caveats (same as always)
- Numbers vary run-to-run (LLM stochasticity); dynamic runs change the questions each time.
- "Source causing error", "missing citations" and all "lift %" values are illustrative (see `DATA_SOURCES_REPORT.md`).
- Citations are sparse this run — lean on Visibility / SOV / Coverage / Battle Cards.

*Figures from `conscious_chemist_aeo_data.json`, run "Conscious Chemist · Organic Jul 31".*
