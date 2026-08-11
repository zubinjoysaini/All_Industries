# How the Numbers Are Calculated — ORGANIC run

*Methodology + worked examples for run:* **"ixigo AEO · Organic Jul 16"**
*Prompt source:* **dynamic · organic (Google Trends)** — 30 questions generated **purely from real trending keywords, with NO brand forced in (0 of 30 name ixigo).**

Read alongside `QUESTIONS_AND_ANSWERS_ORGANIC.md` (the raw answers) and `DATA_SOURCES_REPORT.md` (real vs illustrative). This is the sibling of `HOW_THE_NUMBERS_ARE_CALCULATED.md` (which covers the structured run).

---

## What "organic" means here
Every question was written from actual Google Trends / Autocomplete demand (e.g. *"which flight booking app gives the lowest price for domestic flights in India?"*, *"how do I claim a DGCA refund for a cancelled ticket?"*, *"cheapest flights from India to Dubai?"*). The brand is **never inserted** — so whether ixigo appears is fully organic. This measures **real-world visibility on the questions people actually ask**, not brand coverage.

Denominator for percentages = **30 questions × 4 engines = 120 answer-slots.**

---

## 1. Headline KPIs (Visibility & SOV)

| KPI | Formula | Organic result | (Structured run) |
|---|---|---|---|
| Appears in prompts | slots where ixigo appears ÷ 120 | **28%** | 75% |
| Recommended | slots where ixigo recommended ÷ 120 | **24%** | 57% |
| Cited (ixigo.com) | slots citing an ixigo domain ÷ 120 | **4%** | 7% |
| Mentioned, not recommended | appears − recommended | **4%** | 18% |

**Reading it:** on organic demand, ixigo surfaces in only ~1 in 4 answers, and is actively recommended in ~1 in 4.

---

## 2. Share of Voice (recommendation share)

SOV = (times a brand is recommended) ÷ (total recommendations across all brands).

| Brand | Organic SOV |
|---|---|
| Skyscanner | 19% |
| MakeMyTrip | 17% |
| Google Flights | 16% |
| Goibibo | 12% |
| **ixigo** | **11% (5th)** |
| Cleartrip | 11% |
| EaseMyTrip | 10% |
| Yatra | 5% |

**Key finding:** on real search demand, ixigo is **5th** — the AI engines recommend Skyscanner, MakeMyTrip, Google Flights and Goibibo ahead of it. (In the structured/brand-forced run ixigo was #1 at 24% — because half those questions were *about* ixigo.)

---

## 3. Average recommendation rank (lower = better)

Google Flights 2.1 · MakeMyTrip 2.2 · Skyscanner 2.5 · Goibibo 3.4 · Cleartrip 3.5 · **ixigo 3.9** · Yatra 4.4 · EaseMyTrip 4.6.

Even when ixigo *is* recommended organically, it sits near the bottom (rank ~3.9) — usually named late in a list, not as the top pick.

---

## 4. Prompt coverage score

`score = (appear×0.4 + recommended×0.4 + cited×0.2) ÷ (questions_in_category × engines) × 100`

| Category | Score | Note |
|---|---|---|
| Discovery | 70 | ixigo shows up in "best travel apps" lists |
| Comparison | 49 | mixed |
| Commercial | 47 | "best/cheapest app" — competitors lead |
| Transactional | 7 | route/price queries — nearly invisible |
| Trust | 4 | these organic Qs were about *other* brands' trust (Skyscanner, etc.) |
| Brand | 4 | organic "brand" Qs were about *other* named brands, not ixigo |

*(Brand/Trust scores are low because organic brand/trust questions surfaced from the keywords were about competitors like Skyscanner/Zomunk — so ixigo doesn't appear in them. This is expected for organic mode.)*

---

## 5. Citations & Source influence

Top cited domains (count): skyscanner.com 15 · makemytrip.com 14 · google.com 13 · kayak.com 11 · emirates.com 9 · goibibo.com 8 · airarabia.com 8 · cleartrip.com 7. **ixigo.com is not in the top tier** — organically, engines lean on competitor and aggregator domains. (Perplexity ran fully, so citations are richer here: 47 source-bearing answers.)

---

## 6. Answer accuracy

Only **84 accuracy checks** (vs ~385 in the structured run) — because far fewer organic questions mention ixigo, there are fewer ixigo claims to fact-check. Accuracy remains ground-truthed against `IXIGO_FACTS` (ixigo only).

---

## 7. Battle Cards — the gap list

**22 battle cards.** On organic mode, most are **ixigo-absent** (rank "—"): competitors win the exact demand queries, e.g.
- *"How do I book a flight on MakeMyTrip step by step?"* → MakeMyTrip
- *"How do I find the cheapest flights from India to Dubai?"* → Skyscanner
- *"Cheapest flight from Mumbai to Delhi this week?"* → Google Flights

These are the concrete "engines send this demand to competitors, not us" list.

> Battle-card / initiative **lift %** are heuristic estimates, not forecasts (see `DATA_SOURCES_REPORT.md`).

---

## 8. Organic vs Structured — one-line summary

- **Structured** (brand-forced questions): ixigo looks dominant (75% appear, #1 SOV) — but that's because the questions name ixigo. Good for testing brand/accuracy coverage.
- **Organic** (real demand, brand-neutral): ixigo appears 28%, ranks **5th** in SOV, rank ~3.9 when recommended, rarely cited. **This is the true competitive picture** on what people actually search.

**Use the organic run as the reality check; use structured to show ixigo's brand-query strength.**

---
*Figures from the run stored in `ixigo_aeo_data.json` labelled "ixigo AEO · Organic Jul 16". Numbers vary run-to-run (LLM stochasticity) and dynamic runs change the questions each time.*
