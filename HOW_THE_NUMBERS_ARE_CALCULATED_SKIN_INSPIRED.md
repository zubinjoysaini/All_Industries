# How the Numbers Are Calculated — SkinInspired (ORGANIC)

*Run:* **"SkinInspired · Organic Aug 09"**
*Prompt source:* **dynamic · organic (Google Trends)** — 30 questions generated purely from real trending skincare keywords, **no brand forced in (0 of 30 name SkinInspired).**

Read alongside `QUESTIONS_AND_ANSWERS_SKIN_INSPIRED.md` (raw answers) and `DATA_SOURCES_REPORT.md` (real vs illustrative). Same methodology as the other AEO reports.

---

## What was measured
Questions came from actual Google Trends / Autocomplete skincare demand in India (e.g. *"best vitamin C serum for brightening"*, *"best retinol creams for anti-ageing"*, *"hydrating sunscreens for oily skin"*, *"which new Indian skincare brands launched recently"*). The brand is never inserted, so whether **SkinInspired** appears is fully organic.

**Tracked brands:** SkinInspired (primary) + Minimalist, The Derma Co, Deconstruct, Dot & Key, Foxtale, Conscious Chemist, Dr. Sheth's.
**Denominator:** 30 questions × 4 engines = **120 answer-slots.**

---

## 1. Headline KPIs

| KPI | Formula | SkinInspired |
|---|---|---|
| Appears in prompts | slots where SkinInspired appears ÷ 120 | **1%** |
| Recommended | slots where recommended ÷ 120 | **0%** |
| Cited (own site) | slots citing skininspired.in ÷ 120 | **0%** |
| Mentioned, not recommended | appears − recommended | **1%** |

On real skincare demand, **SkinInspired is effectively absent** from AI answers — it surfaced in ~1 of 120 answer-slots and was **never recommended**.

---

## 2. Share of Voice — who the engines actually recommend

| Brand | SOV |
|---|---|
| **Minimalist** | **44%** |
| **Dot & Key** | **24%** |
| The Derma Co | 18% |
| Deconstruct | 6% |
| Foxtale | 4% |
| Dr. Sheth's | 4% |
| **SkinInspired** | **0% (not recommended in any answer)** |

Minimalist alone owns ~44% of AI recommendation share; Minimalist + Dot & Key + The Derma Co = **~86%**. Even the premium peer **Dr. Sheth's (4%)** and mass brand **Deconstruct (6%)** are recommended while SkinInspired is not.

---

## 3. Appearance vs. competitor set
Minimalist 27% · Dot & Key 14% · The Derma Co 12% · Deconstruct 4% · Foxtale 3% · Dr. Sheth's 3% · **SkinInspired 1%** · Conscious Chemist 1%.

## 4. Average recommendation rank
Minimalist 1.8 · Dot & Key 3.1 · The Derma Co 3.2 · Deconstruct 3.2 · Dr. Sheth's 3.7 · Foxtale 4.3. **SkinInspired does not appear** — never recommended with a rank.

## 5. Prompt coverage score
Transactional 2 · Commercial 0 · Trust 0 · Comparison 0 · Discovery 0. **Zero footprint** across essentially every skincare query type.

## 6. Citations & Source influence
Very thin (nykaa.com, amazon.com, minimalist.in — 1 each). Skincare answers rarely returned URLs, and skininspired.in was **not cited**. Low-signal this run.

## 7. Answer accuracy
**0 checks** — no organic answer mentioned SkinInspired, so there were no claims to fact-check.

## 8. Battle Cards — where the demand goes instead
**14 cards, all SkinInspired-absent**, and almost all won by **Minimalist**:
- *"Best retinol body serum in India"* → Minimalist
- *"Best vitamin C serum for brightening"* → Minimalist
- *"Best anti-ageing serum for Indian skin"* → Minimalist
- *"Which new Indian skincare brands launched recently"* → Minimalist
- *"Hydrating sunscreens for oily skin"* → Minimalist

Even the *"new skincare brands"* discovery query — where a 2022 brand like SkinInspired should surface — goes to Minimalist, not SkinInspired.

---

## 9. One-line story for the pitch
**On real skincare search demand, AI engines essentially never surface SkinInspired (1% appearance, 0% recommendation share, 0 recommendations). Minimalist / Dot & Key / The Derma Co own ~86% of the recommendation share. SkinInspired has effectively no Answer-Engine footprint — the largest possible gap, and a wide-open opportunity.**

---

## Caveats
- Numbers vary run-to-run (LLM stochasticity); dynamic runs change the questions each time.
- "Source causing error", "missing citations", all "lift %" are illustrative (see `DATA_SOURCES_REPORT.md`).
- Citations sparse — lean on Visibility / SOV / Coverage / Battle Cards.

*Figures from `skin_inspired_aeo_data.json`, run "SkinInspired · Organic Aug 09".*
