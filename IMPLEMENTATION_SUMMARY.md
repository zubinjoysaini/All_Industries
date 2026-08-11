# ixigo AEO Console — What Was Built (Plain-English Summary)

*A simple guide to what this project does, what was done in this work session, and where everything lives.*

---

## 1. What is this project, in one paragraph?

When people ask AI assistants (ChatGPT, Gemini, Perplexity, Claude) travel questions like *"best flight booking app in India"*, do those AIs mention and recommend **ixigo** — or its competitors? This tool measures exactly that. It asks the four big AI engines a fixed set of 30 travel questions, collects their answers, and then uses AI to analyse those answers: how often ixigo shows up, whether it's recommended, where it ranks, what sources the AIs trust, and whether the facts they state about ixigo are correct. The results are shown in a clean dashboard. Think of it as **"SEO, but for AI answers"** — the industry calls it AEO (Answer Engine Optimization).

---

## 0. New here? Read it in this order (10-minute grasp)

If you know 0% about this project, follow these steps and you'll "get it":

1. **Open the dashboard** (see section 6 to run it). Look at the **Visibility & SOV** tab first — the four big numbers tell you, at a glance, how visible ixigo is in AI answers.
2. **Click the "Q&A & Sources" tab.** This is the *raw material* — the actual 30 questions and what each AI literally answered. Reading 3–4 of these makes the whole project click: everything else is just analysis of these answers.
3. **Read this file, sections 1–3** — what it is, how it flows, and what each of the 9 tabs means.
4. **Open `QUESTIONS_AND_ANSWERS.md`** — the same Q&A as a document, easy to skim.
5. **Open `DATA_SOURCES_REPORT.md`** — this tells you, for every number, whether it's *real* or an *illustrative placeholder*. Read this before presenting to anyone.

**The one mental model to hold onto:** *Ask 4 AIs the same 30 travel questions → save their answers → let AI grade those answers → show the grades as charts.* That's the entire product.

**Which files to read, and why:**
| File | Read it to understand… |
|---|---|
| `IMPLEMENTATION_SUMMARY.md` (this) | The big picture + what was built |
| `QUESTIONS_AND_ANSWERS.md` | What the AIs actually said (the raw data) |
| `DATA_SOURCES_REPORT.md` | Where each number comes from; real vs placeholder |
| `ixigo_aeo_v2.py` | The app code itself (only if you're technical) |

---

## 2. How it works (the flow)

```
30 fixed questions  ─▶  asked to 4 AI engines  ─▶  120 answers collected
                                                        │
                                                        ▼
                             Claude Haiku reads each answer and extracts:
                             • which brands appear        • whether ixigo is recommended + rank
                             • which sources are cited     • whether ixigo facts are correct
                                                        │
                                                        ▼
                                     Saved to ixigo_aeo_data.json
                                                        │
                                                        ▼
                                 Dashboard reads the file and shows 8 views
```

The **dashboard never calls any AI** — it just reads the saved results. AI is only used when you run an analysis.

---

## 3. The 9 dashboard views (what each answers)

| View | Business question it answers |
|---|---|
| **Visibility & SOV** | How often does the brand appear / get recommended vs competitors? |
| **Position** | When recommended, does it rank 1st, 2nd, 3rd…? |
| **Citations** | Which websites do the AIs cite when talking about flights? |
| **Answer accuracy** | Are the AIs stating correct facts about ixigo? Where do they get it wrong? |
| **Prompt coverage** | Which *types* of questions is the brand strong/weak on? |
| **Content-answer fit** | What kind of content do AIs prefer to quote — and what's missing on the site? |
| **Source influence** | Which websites most shape what the AIs say? |
| **Actionable insights** | What to do next, and the exact questions where competitors win (Battle Cards)? |
| **Q&A & Sources** | The raw prompts, verbatim answers, and cited sources — **downloadable to Excel/CSV**. |

**Focus brand selector (sidebar):** the whole dashboard can be re-pointed at any brand — pick "MakeMyTrip" and every chart re-pivots to show *its* visibility, position, battle cards, etc. Same underlying data; the analysis is unchanged. (The Answer-accuracy tab is the one exception — its fact-check is defined for ixigo only.)

---

## 4. What was done in this session

### a) Got it running with real data
- Fixed the environment (the app runs from a `.venv`, not the conda env the old notes mentioned; installed the missing `plotly` chart library).
- Verified all four AI engines + the analysis model work with the API keys.
- Ran a **real, full analysis** — 120 live answers — so the dashboard shows genuine data instead of "No data yet".

### b) Fixed a real data bug
- The AI analysis was returning ixigo's name in different spellings (`ixigo`, `Ixigo`, `IXIGO`) and counting them as **three different brands**. This was **under-counting ixigo** and cluttering the charts.
- Added name-normalisation so all spellings map to one brand. After the fix, ixigo's true numbers appeared: it actually **leads** — appears in 79% of answers and holds 23% share-of-voice (ahead of MakeMyTrip).

### c) Built the "Battle Cards" (the headline feature)
- The requirement document specifically asked to *"show the exact prompts where competitors outrank ixigo, explain why, and quantify the gain."* This was previously an empty placeholder.
- It now generates automatically from the run: the exact questions where ixigo loses, which competitor wins, on how many engines, and the influencing sources. Example finding: on *"best flight booking app"* and *"cheapest Bangalore→Delhi"*, ixigo isn't recommended at all — Skyscanner/MakeMyTrip win across all four engines.

### d) Made the recommendations data-driven
- The "Recommended initiatives" list now targets the **weakest categories from the actual run** (route pages, "best app" pages), so the advice lines up with the Battle Cards instead of being generic.

### e) Fixed the layout / display problems
- Removed a black bar at the top and a large empty gap that forced scrolling (caused by a stray full-screen-height empty element).
- Made the sidebar collapse **and** re-open reliably (the re-open button was hidden — now it's a clear button in the top-left).

### f) Prepared for deployment
- Wrote ready-to-use files to put the dashboard online safely on a VPS **without disturbing other sites** running on the same server (uses an outbound Cloudflare tunnel — no web-server or firewall changes).

### g) Made it multi-brand (Focus Brand selector)
- Added a sidebar dropdown to switch the "focus brand" to any of the 8 tracked brands. The entire dashboard re-pivots instantly to that brand's perspective — no re-run, no extra API cost — because the stored data already covers every brand. The analysis logic is unchanged; it's just re-pointed.

### h) Added the "Q&A & Sources" tab with Excel/CSV download
- A new tab listing every prompt, each engine's full answer, and the sources cited — the raw data behind all the charts. It has **Download Excel (.xlsx)** and **Download CSV** buttons so anyone can open the underlying data in Excel.

---

## 5. Where everything lives

| File | What it is |
|---|---|
| `ixigo_aeo_v2.py` | The main dashboard app |
| `ixigo_aeo_data.json` | The saved analysis results the dashboard reads |
| `run_headless.py` | Runs a fresh analysis fast (parallel, ~3 min) from the command line |
| `QUESTIONS_AND_ANSWERS.md` | Every question and each engine's full answer (the raw data) |
| `DATA_SOURCES_REPORT.md` | For each dashboard number: where it comes from, and what's real vs illustrative |
| `IMPLEMENTATION_SUMMARY.md` | This document |
| `requirements-deploy.txt` | The exact libraries needed to run it |
| `deploy/` | VPS deployment files (`vps_deploy.sh`, service files, nginx config) |

---

## 6. How to run it

**View the dashboard locally:**
```
cd All_Industries
.venv/bin/streamlit run ixigo_aeo_v2.py
```
Then open the link it prints (e.g. http://localhost:8501). The saved data loads automatically.

**Run a fresh analysis (costs API money, ~3 min):**
```
.venv/bin/python run_headless.py
```

---

## 7. Honest limitations (good to know before presenting)

- **Citations are thin** — only Perplexity returns website links; the other three engines usually answer without citing sources. So the Citations/Influence views are lighter than the others.
- **A few values are illustrative, not measured** — the "source causing error" labels, the "missing citations" list, and all the "lift %" estimates are placeholders. The core numbers (visibility, recommendation, position, coverage, accuracy verdicts, battle cards) are real. See `DATA_SOURCES_REPORT.md` for the exact breakdown.
- **Accuracy depends on a stored facts list** — the tool judges AI claims against a hard-coded `IXIGO_FACTS` block in the code; keep that current for trustworthy accuracy results.
- **Numbers vary between runs** — AI answers are not identical each time, so a re-run will shift the figures slightly.
