# -*- coding: utf-8 -*-
"""
ixigo AEO Console v2
Dark-mode intelligence dashboard matching ixigo-aeo-console.jsx
Real data: 30 fixed prompts x 4 engines + Claude Haiku analysis passes
"""
import streamlit as st
import anthropic, json, time, re, os
from datetime import datetime
from collections import defaultdict
from dotenv import load_dotenv
load_dotenv()

st.set_page_config(page_title="AEO Console", page_icon="\u2728",
                   layout="wide", initial_sidebar_state="expanded")

# ───────────────────────────────────────────────────────────────────────────
# CSS — dark theme matching ixigo-aeo-console.jsx exactly
# ───────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap');
*,*::before,*::after{box-sizing:border-box}
:root{
  --bg:#0a0d14;--panel:#111621;--panel2:#161d2c;
  --border:#232b3d;--border-s:#1b2233;
  --text:#e7ecf4;--text2:#c8d4e3;--muted:#a8b4c8;--faint:#6b7a96;
  --signal:#3fd7c4;--sdim:#1a3f3c;
  --amber:#f2a341;--rose:#e2637a;--green:#5fd97e;
  --wash:#0d1119;
  --mono:'IBM Plex Mono','SF Mono',monospace;
  --disp:'Space Grotesk','Inter',sans-serif;
  --body:'Inter',sans-serif;
}
html,body,[class*="css"]{font-family:var(--body)!important;background:var(--bg)!important;color:var(--text)!important}
/* ── Kill Streamlit chrome + the top gap ───────────────────────────────────
   The empty space above .main-pad is the main container's default top padding
   (~6rem) that Streamlit adds to clear its fixed header. We take the header out
   of flow (position:absolute, transparent) so it paints no black bar and
   reserves no height, then zero every known top-padding source. The sidebar
   and its expand/collapse control are explicitly kept. */
#MainMenu,footer{display:none!important}
/* Hide the toolbar's clutter (Deploy / Stop / ⋮) but NOT the toolbar itself —
   the sidebar-reopen button is a child of stToolbar and must stay rendered. */
[data-testid="stToolbarActions"],[data-testid="stStatusWidget"],[data-testid="stMainMenu"],[data-testid="stDecoration"]{display:none!important}
[data-testid="stHeader"]{background:transparent!important;box-shadow:none!important;position:absolute!important;height:0!important;min-height:0!important;z-index:5}
[data-testid="stApp"]{background:var(--bg)!important;top:0!important}
[data-testid="stAppViewContainer"]{background:var(--bg)!important}
[data-testid="stMain"]{padding-top:0!important}
[data-testid="stMainBlockContainer"],.block-container,.stMainBlockContainer{padding:18px 32px 48px!important;max-width:100%!important}
.appview-container .main .block-container{padding-top:18px!important}
/* In-sidebar collapse control («) — always visible, not hover-gated */
[data-testid="stSidebarCollapseButton"]{visibility:visible!important;opacity:1!important;display:block!important}
[data-testid="stSidebarCollapseButton"] button{visibility:visible!important;color:var(--muted)!important}
/* Reopen control (shown when the sidebar is collapsed). It normally renders
   0×0 inside the zeroed header, leaving no icon — pin it top-left as a real,
   clearly visible button so the sidebar can always be brought back. */
[data-testid="stExpandSidebarButton"]{position:fixed!important;top:10px!important;left:10px!important;z-index:1000!important;display:inline-flex!important;align-items:center!important;justify-content:center!important;visibility:visible!important;width:38px!important;height:34px!important;min-width:38px!important;background:var(--panel2)!important;border:1px solid var(--border)!important;border-radius:8px!important;box-shadow:0 2px 8px rgba(0,0,0,.4)!important}
[data-testid="stExpandSidebarButton"] *{color:var(--signal)!important;fill:var(--signal)!important;visibility:visible!important}
section[data-testid="stSidebar"]{background:var(--wash)!important;border-right:1px solid var(--border)!important;box-shadow:none!important}
section[data-testid="stSidebar"] .block-container{padding:22px 14px!important}
section[data-testid="stSidebar"] *{color:var(--muted)!important}
section[data-testid="stSidebar"] .stRadio>div{gap:0!important}
section[data-testid="stSidebar"] .stRadio label{
  font-size:13px!important;padding:9px 10px!important;border-radius:7px!important;
  border-left:2px solid transparent!important;cursor:pointer;width:100%;
  display:flex;align-items:center;gap:8px;
}
section[data-testid="stSidebar"] .stRadio label[data-checked="true"]{
  background:var(--panel2)!important;color:var(--text)!important;
  border-left-color:var(--signal)!important;font-weight:600!important;
}
section[data-testid="stSidebar"] .stButton button{
  background:var(--sdim)!important;color:var(--signal)!important;
  border:1px solid var(--signal)!important;border-radius:7px!important;
  font-size:13px!important;font-weight:600!important;padding:9px 0!important;
  width:100%!important;cursor:pointer!important;
}
section[data-testid="stSidebar"] .stButton button:hover{background:#254e4a!important}
/* Streamlit auto-closes this wrapper into an EMPTY div, so min-height:100vh
   here rendered a full blank viewport above the real content (which flows as
   siblings) — that was the "have to scroll down" gap. Neutralised; real
   content padding now lives on the block container above. */
.main-pad{padding:0;background:var(--bg)}
.pg-hdr{display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:22px}
.pg-title{font-family:var(--disp);font-size:20px;font-weight:600;color:var(--text);margin:0}
.pg-sub{font-size:12.5px;color:var(--faint);margin-top:3px}
.panel{background:var(--panel);border:1px solid var(--border);border-radius:10px;padding:20px 22px;margin-bottom:14px}
.pt{font-family:var(--disp);font-size:14px;font-weight:600;color:var(--text);letter-spacing:.2px;margin:0 0 4px}
.ps{font-size:12.5px;color:var(--muted);margin:0 0 16px;line-height:1.5}
.kc{background:var(--panel);border:1px solid var(--border);border-radius:10px;padding:18px 20px}
.kl{font-size:12px;color:var(--muted);margin-bottom:10px;letter-spacing:.3px}
.kv{font-family:var(--mono);font-size:30px;font-weight:600;color:var(--text);line-height:1}
.kv.risk{color:var(--amber)}
.ku{font-family:var(--mono);font-size:12px;color:var(--green)}
.kd{font-family:var(--mono);font-size:12px;color:var(--rose)}
.br{display:flex;align-items:center;gap:10px;margin-bottom:8px}
.bl{font-size:13px;color:var(--text2);width:140px;flex-shrink:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.bl.us{color:var(--signal);font-weight:600}
.bt{flex:1;height:6px;background:#1a2132;border-radius:4px;overflow:hidden}
.bf{height:100%;border-radius:4px}
.bv{font-family:var(--mono);font-size:12px;color:var(--faint);width:44px;text-align:right}
.bv.us{color:var(--signal)}
.rr{display:flex;justify-content:space-between;align-items:center;padding:10px 12px;border-radius:7px;margin-bottom:6px;border:1px solid var(--border-s)}
.rr.us{background:var(--sdim);border-color:#2c665f}
.rn{font-size:13px;color:var(--text2)}
.rn.us{color:var(--signal);font-weight:600}
.rv{font-family:var(--mono);font-size:14px;color:var(--muted)}
.rv.us{color:var(--signal)}
.th{font-size:11px;color:var(--faint);padding:0 4px 8px;border-bottom:1px solid var(--border-s);letter-spacing:.5px;font-family:var(--mono);text-transform:uppercase}
.tr{padding:10px 4px;border-bottom:1px solid var(--border-s);align-items:center}
.tc{font-size:13px;color:var(--text2);display:flex;align-items:center;gap:6px}
.tc.us{color:var(--signal);font-weight:600}
.tn{font-family:var(--mono);font-size:12px;color:var(--muted);text-align:right}
.tn.us{color:var(--signal)}
.ts{font-size:12px;color:var(--muted);line-height:1.5}
.tw{font-size:12px;color:var(--amber);line-height:1.5}
.ce{margin-bottom:16px}
.ch{display:flex;justify-content:space-between;margin-bottom:5px}
.cc{font-size:13px;color:var(--text)}
.cs{font-family:var(--mono);font-size:12px}
.cs.hi{color:var(--signal)}.cs.md{color:var(--amber)}.cs.lo{color:var(--rose)}
.cg{font-size:11px;color:var(--faint);margin-top:4px}
.ct{height:6px;background:#1a2132;border-radius:4px;overflow:hidden}
.cf{height:100%;border-radius:4px}
.ir{display:flex;align-items:center;gap:16px;margin-bottom:16px}
.ib{width:26px;height:26px;border-radius:50%;flex-shrink:0;display:flex;align-items:center;justify-content:center;font-family:var(--mono);font-size:11px;color:var(--faint);border:1px solid var(--border)}
.im{width:220px;flex-shrink:0}
.id{font-size:13px;color:var(--text2)}
.id.us{color:var(--signal);font-weight:600}
.in{font-size:11.5px;color:var(--faint);margin-top:2px;line-height:1.4}
.it{flex:1;height:6px;background:#1a2132;border-radius:4px;overflow:hidden}
.iv{font-family:var(--mono);font-size:12px;color:var(--muted);width:30px;text-align:right}
.bc{border:1px solid var(--border-s);border-radius:8px;padding:16px;background:var(--wash);margin-bottom:10px}
.bq{font-size:13.5px;color:var(--text);font-style:italic;margin-bottom:8px}
.bm{display:flex;gap:18px;font-size:12px;color:var(--muted);margin-bottom:8px}
.by{font-size:12.5px;color:var(--muted);line-height:1.55}
.pill{font-family:var(--mono);font-size:11px;padding:3px 8px;border-radius:5px;white-space:nowrap;display:inline-block}
.ps-{background:var(--sdim);color:var(--signal)}
.pa-{background:#3a2a13;color:var(--amber)}
.pr-{background:#3a1a22;color:var(--rose)}
.pd-{background:#1a2132;color:var(--muted)}
.fi{display:flex;align-items:center;gap:10px;font-size:13px;color:var(--text);padding:8px 10px;background:var(--wash);border-radius:6px;margin-bottom:6px}
.mi{display:flex;gap:8px;font-size:13px;color:var(--muted);line-height:1.5;margin-bottom:10px}
.rd{font-size:13px;color:var(--muted);line-height:1.6;margin:0}
.es{text-align:center;padding:60px 20px}
.et{font-family:var(--disp);font-size:18px;font-weight:600;color:var(--text);margin-bottom:8px}
.eu{font-size:13px;color:var(--muted);line-height:1.6;max-width:420px;margin:0 auto}
.sb-logo{display:flex;align-items:center;gap:9px;padding:0 8px;margin-bottom:22px}
.sb-icon{width:28px;height:28px;border-radius:7px;background:var(--sdim);display:flex;align-items:center;justify-content:center;flex-shrink:0}
.sb-name{font-family:var(--disp);font-size:14px;font-weight:700;color:var(--text)!important;letter-spacing:.2px}
.sb-tag{font-size:10.5px;color:var(--faint)!important;font-family:var(--mono);letter-spacing:.4px}
.sb-sec{font-family:var(--mono);font-size:10px;color:var(--faint)!important;letter-spacing:.6px;text-transform:uppercase;margin-bottom:6px;padding:0 10px}
.sb-ft{font-size:11px;color:var(--faint)!important;line-height:1.5;padding:12px 10px;border-top:1px solid var(--border-s);margin-top:16px}
.dot{width:6px;height:6px;border-radius:50%;background:var(--signal);display:inline-block;margin-right:5px}
.run-ft{margin-top:24px;padding-top:14px;border-top:1px solid var(--border-s);font-size:11px;color:var(--faint);display:flex;justify-content:space-between}
</style>
""", unsafe_allow_html=True)

# ───────────────────────────────────────────────────────────────────────────
# CONSTANTS
# ───────────────────────────────────────────────────────────────────────────
# Brand/industry config — switch brand via env AEO_BRAND (default "ixigo").
import brand_config
CFG       = brand_config.get_config()
DATA_FILE = CFG["data_file"]
PRIMARY   = CFG["primary"]
BRANDS    = CFG["brands"]
FACTS     = CFG["facts"]
INDUSTRY  = CFG["industry"]
# View-only public deploys: set env AEO_DEMO_MODE=1 to hide the run controls
DEMO_MODE = os.getenv("AEO_DEMO_MODE","").strip().lower() in ("1","true","yes","on")

# Brand-name normaliser — the Haiku passes return case/spacing variants
# ("ixigo","Ixigo","IXIGO","ClearTrip","make my trip"). Without this they
# split into separate brands and undercount our own appearance/SOV.
_CANON   = {b.lower().replace(" ","").replace(".",""): b for b in BRANDS}
_ALIASES = {"mmt":"MakeMyTrip","makemytripcom":"MakeMyTrip",
            "cleartripcom":"Cleartrip","googleflightscom":"Google Flights",
            "skyscannercom":"Skyscanner","ixigocom":"ixigo",
            "thedermaco":"The Derma Co","dermaco":"The Derma Co",
            "dotandkey":"Dot & Key","consciouschemist":"Conscious Chemist",
            "skininspiredin":"SkinInspired","skininspired":"SkinInspired",
            "drsheths":"Dr. Sheth's","drsheth's":"Dr. Sheth's","drsheth":"Dr. Sheth's"}
def canon_brand(name:str) -> str:
    if not name: return name
    key = name.strip().lower().replace(" ","").replace(".","")
    return _CANON.get(key) or _ALIASES.get(key) or name.strip()
ENGINES   = {
    "ChatGPT":    {"model":"gpt-4o",            "color":"#3fd7c4"},
    "Gemini":     {"model":"gemini-2.5-flash",  "color":"#6d9eeb"},
    "Perplexity": {"model":"sonar",             "color":"#f2a341"},
    "Claude":     {"model":"claude-sonnet-4-6", "color":"#e8a87c"},
}

# Fixed benchmark prompts are brand-specific and live in brand_config. Only
# brands that define them (ixigo) offer the "Fixed benchmark" mode; every other
# brand uses dynamic (Google Trends) prompts, so no cross-industry leakage.
FIXED_PROMPTS = CFG.get("fixed_prompts", {})
ALL_PROMPTS   = [(cat,q) for cat,qs in FIXED_PROMPTS.items() for q in qs]
HAS_FIXED     = bool(FIXED_PROMPTS)

NAV = [
    ("overview",  "\u2708  Visibility & SOV"),
    ("position",  "\u2195  Position"),
    ("citations", "\u201d  Citations"),
    ("accuracy",  "\U0001f6e1  Answer accuracy"),
    ("coverage",  "\u25ce  Prompt coverage"),
    ("content",   "\u2261  Content-answer fit"),
    ("influence", "\u25c9  Source influence"),
    ("actions",   "\u2295  Actionable insights"),
    ("qa",        "\u25a4  Q&A & Sources"),
]

# ───────────────────────────────────────────────────────────────────────────
# API HELPERS
# ───────────────────────────────────────────────────────────────────────────
def _env(k):
    v = os.getenv(k)
    if not v: raise ValueError(f"{k} missing from .env")
    return v

def fetch_answer(engine:str, question:str) -> str:
    try:
        if engine == "ChatGPT":
            from openai import OpenAI
            c = OpenAI(api_key=_env("OPENAI_API_KEY"))
            r = c.chat.completions.create(model=ENGINES[engine]["model"], max_tokens=500,
                messages=[{"role":"user","content":question}])
            return r.choices[0].message.content or ""
        elif engine == "Claude":
            c = anthropic.Anthropic(api_key=_env("ANTHROPIC_API_KEY"))
            r = c.messages.create(model=ENGINES[engine]["model"], max_tokens=500,
                messages=[{"role":"user","content":question}])
            return r.content[0].text
        elif engine == "Gemini":
            from google import genai
            c = genai.Client(api_key=_env("GEMINI_API_KEY"))
            r = c.models.generate_content(model=ENGINES[engine]["model"], contents=question)
            return r.text or ""
        elif engine == "Perplexity":
            from openai import OpenAI
            c = OpenAI(api_key=_env("PERPLEXITY_API_KEY"), base_url="https://api.perplexity.ai")
            r = c.chat.completions.create(model=ENGINES[engine]["model"], max_tokens=500,
                messages=[{"role":"user","content":question}])
            return r.choices[0].message.content or ""
    except Exception as e:
        return f"__ERROR__: {e}"
    return ""

def _haiku(prompt:str, tokens:int=400) -> str:
    try:
        c = anthropic.Anthropic(api_key=_env("ANTHROPIC_API_KEY"))
        m = c.messages.create(model="claude-haiku-4-5-20251001", max_tokens=tokens,
            messages=[{"role":"user","content":prompt}])
        return re.sub(r"```json|```", "", m.content[0].text.strip()).strip()
    except Exception:
        return "{}"

def detect_brand_mentions(ans:str) -> dict:
    if not ans or ans.startswith("__ERROR__"): return {}
    raw = _haiku(f"""Analyse this AI answer about {INDUSTRY}.
Answer: \"\"\"{ans[:2000]}\"\"\"
Brand list: {', '.join(BRANDS)}
Which brands appear AS companies? Return ONLY JSON: {{"Brand": count}}. Return {{}} if none. No explanation.""")
    try: return json.loads(raw)
    except: return {}

def analyze_rec_position(ans:str) -> dict:
    if not ans or ans.startswith("__ERROR__"): return {}
    raw = _haiku(f"""Analyse this AI answer about {INDUSTRY}.
Answer: \"\"\"{ans[:2000]}\"\"\"
Brands: {', '.join(BRANDS)}
For each brand that appears: Is it RECOMMENDED (explicitly endorsed)? Position (1=first rec, null if not rec)? Short context quote (max 12 words)?
Return ONLY JSON: {{"Brand": {{"recommended": true, "position": 1, "context": "quote"}}}}. Return {{}} if none. JSON only.""", tokens=500)
    try:
        m = re.search(r"\{.*\}", raw, re.DOTALL)
        return json.loads(m.group(0)) if m else {}
    except: return {}

def extract_sources(ans:str, engine:str) -> list:
    if not ans or len(ans)<50 or ans.startswith("__ERROR__"): return []
    raw = _haiku(f"""Extract all sources/URLs/citations from this {engine} answer.
Answer: \"\"\"{ans[:2000]}\"\"\"
Return ONLY JSON array: [{{"domain": "example.com", "url": "url or empty", "title": "title"}}]
Return [] if none. JSON only.""")
    try:
        m = re.search(r"\[.*?\]", raw, re.DOTALL)
        if m:
            srcs = json.loads(m.group(0))
            return [s for s in srcs if isinstance(s,dict) and s.get("domain")]
        return []
    except:
        urls = re.findall(r"https?://[\w./\-?=&#%+]+", ans)
        return [{"domain": re.sub(r"https?://(?:www\.)?([^/]+).*",r"\1",u),"url":u,"title":""} for u in urls[:5]]

def check_accuracy(ans:str, question:str) -> list:
    if not ans or PRIMARY.lower() not in ans.lower() or ans.startswith("__ERROR__"): return []
    raw = _haiku(f"""Fact-check claims about {PRIMARY} in this AI answer.
Q: "{question}"
Answer: \"\"\"{ans[:2000]}\"\"\"
Verified facts: {FACTS}
For each checkable {PRIMARY} statement, return verdict: correct|incorrect|outdated|missing|hallucination.
Return ONLY JSON array (max 5): [{{"claim": "...", "verdict": "correct", "detail": "..."}}]
Return [] if {PRIMARY} not discussed. JSON only.""", tokens=500)
    try:
        m = re.search(r"\[.*?\]", raw, re.DOTALL)
        if m:
            items = json.loads(m.group(0))
            return [i for i in items if isinstance(i,dict) and i.get("verdict")]
        return []
    except: return []

def synth_content_fit(answers_by_cat:dict) -> list:
    results = []
    for cat, answers in answers_by_cat.items():
        sample = " | ".join(answers[:3])
        raw = _haiku(f"""For '{cat}' {INDUSTRY} queries, these AI answers were given: {sample[:1500]}
What content pattern/structure is cited? What gap on {PRIMARY}'s website causes lower visibility?
Return JSON: {{"pattern": "...", "gap": "..."}}""", tokens=200)
        try:
            m = re.search(r"\{.*?\}", raw, re.DOTALL)
            if m:
                d = json.loads(m.group(0))
                results.append({"category":cat,"pattern":d.get("pattern",""),"gap":d.get("gap","")})
        except:
            results.append({"category":cat,"pattern":"Analysis unavailable","gap":"Manual audit required"})
    return results

# ───────────────────────────────────────────────────────────────────────────
# STORAGE
# ───────────────────────────────────────────────────────────────────────────
def load_data() -> dict:
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE) as f: return json.load(f)
        except: pass
    return {"runs": []}

def save_data(data:dict):
    with open(DATA_FILE,"w") as f: json.dump(data,f,indent=2)

# ───────────────────────────────────────────────────────────────────────────
# METRIC AGGREGATOR
# ───────────────────────────────────────────────────────────────────────────
def compute_metrics(run:dict, primary:str=PRIMARY) -> dict:
    # `primary` = the brand the dashboard is focused on. All analysis is
    # brand-agnostic in storage; this just re-pivots the same data to whichever
    # brand is selected, so any brand in BRANDS can be the subject.
    answers     = run.get("answers",{})
    brand_m     = run.get("brand_mentions",{})
    rec_data    = run.get("recommendations",{})
    sources_d   = run.get("sources",{})
    accuracy_d  = run.get("accuracy",[])
    content_fit = run.get("content_fit",[])
    eng_used    = run.get("engines_used", list(ENGINES.keys()))
    pused       = run.get("prompts_used", ALL_PROMPTS)

    # Derive category structure from THIS run's prompts (works for both the
    # fixed benchmark and dynamically-generated prompt sets).
    run_pairs = [(p[0],p[1]) for p in pused if isinstance(p,(list,tuple)) and len(p)>=2]
    if not run_pairs: run_pairs = list(ALL_PROMPTS)
    cat_to_qs = {}
    for c,q in run_pairs: cat_to_qs.setdefault(c,[]).append(q)
    q_to_cat = {q:c for c,q in run_pairs}

    total_ans    = len([v for v in answers.values() if v and not v.startswith("__ERROR__")])
    total_prompts= len(set(q for _,q in run_pairs)) * len(eng_used) if run_pairs and eng_used else max(total_ans,1)

    brand_appear   = defaultdict(set)
    brand_rec_keys = defaultdict(set)
    brand_positions= defaultdict(list)
    brand_contexts = defaultdict(list)

    for key,info in rec_data.items():
        parts = key.split("||")
        if len(parts)<3: continue
        eng,q,brand = parts[0],parts[1],canon_brand(parts[2])
        if not isinstance(info,dict): continue
        brand_appear[brand].add((eng,q))
        if info.get("recommended"):
            brand_rec_keys[brand].add((eng,q))
            pos = info.get("position")
            if pos and isinstance(pos,int): brand_positions[brand].append(pos)
        ctx = info.get("context","")
        if ctx: brand_contexts[brand].append({"engine":eng,"question":q,"context":ctx,"position":info.get("position"),"recommended":info.get("recommended",False)})

    for key,count in brand_m.items():
        parts = key.split("||")
        if len(parts)<3: continue
        eng,q,brand = parts[0],parts[1],canon_brand(parts[2])
        if count and count>0: brand_appear[brand].add((eng,q))

    denom = max(total_prompts,1)
    appear_pct = round(len(brand_appear.get(primary,set()))/denom*100)
    rec_pct    = round(len(brand_rec_keys.get(primary,set()))/denom*100)
    mnr_pct    = max(0,appear_pct-rec_pct)

    # domain token used to detect "our own site" citations (e.g. ixigo -> ixigo)
    primary_token = primary.lower().split()[0]
    own_cite_keys = set()
    for key,srcs in sources_d.items():
        if any(primary_token in s.get("domain","").lower() for s in srcs): own_cite_keys.add(key)
    cited_pct = round(len(own_cite_keys)/denom*100)

    kpis = [
        {"key":"appear","label":"Appears in prompts",         "value":appear_pct,"unit":"%","is_risk":False},
        {"key":"rec",   "label":"Recommended",                 "value":rec_pct,   "unit":"%","is_risk":False},
        {"key":"cite",  "label":f"Cited ({primary_token}.com as source)", "value":cited_pct,  "unit":"%","is_risk":False},
        {"key":"mnr",   "label":"Mentioned, not recommended",  "value":mnr_pct,   "unit":"%","is_risk":True},
    ]

    appearance_vs = sorted([
        {"name":b,"value":round(len(brand_appear.get(b,set()))/denom*100),"is_us":b==primary}
        for b in BRANDS
    ], key=lambda x:-x["value"])

    rec_totals = {b:len(brand_rec_keys.get(b,set())) for b in BRANDS}
    total_rec  = max(sum(rec_totals.values()),1)
    sov = sorted([
        {"name":b,"value":round(rec_totals[b]/total_rec*100),"is_us":b==primary}
        for b in BRANDS if rec_totals[b]>0
    ], key=lambda x:-x["value"])

    # brands compared in the position chart: primary + its 2 strongest rivals
    rivals_by_rec = [b for b in sorted(BRANDS, key=lambda b:-rec_totals.get(b,0)) if b!=primary][:2]
    compare_brands = [primary] + rivals_by_rec
    position_dist = []
    for pos_label,pos_val in [("1st",1),("2nd",2),("3rd",3),("4th+",4)]:
        row = {"position":pos_label}
        for b in compare_brands:
            row[b] = sum(1 for p in brand_positions.get(b,[]) if (p==pos_val if pos_val<4 else p>=4))
        position_dist.append(row)

    avg_position = sorted([
        {"name":b,"avg":round(sum(pos)/len(pos),1),"is_us":b==primary}
        for b,pos in brand_positions.items() if pos and b in BRANDS
    ], key=lambda x:x["avg"])

    domain_total = defaultdict(int)
    for key,srcs in sources_d.items():
        for s in srcs:
            dom = s.get("domain","")
            if dom: domain_total[dom] += 1
    total_cites = max(sum(domain_total.values()),1)
    citations = [
        {"domain":d,"freq":c,"share":round(c/total_cites*100),"is_us":primary_token in d.lower()}
        for d,c in sorted(domain_total.items(),key=lambda x:-x[1])[:12]
    ]
    source_influence = [
        {"domain":d,"weight":c,"is_us":primary_token in d.lower(),"note":"Primary brand — cited for brand queries" if primary_token in d.lower() else "Competitor or reference source"}
        for d,c in sorted(domain_total.items(),key=lambda x:-x[1])[:8]
    ]

    ref_domains = CFG.get("ref_domains", ["wikipedia.org","reddit.com","youtube.com"])
    all_doms = set(domain_total.keys())
    missing_cites = [
        f"{ref} — {primary} not cited from this domain in any answer"
        for ref in ref_domains if not any(ref in d for d in all_doms)
    ]

    # Accuracy fact-checking is ground-truthed against the configured primary
    # brand only. Blank it when the focus brand is a competitor.
    if primary.lower() != PRIMARY.lower():
        accuracy_d = []
    vc = defaultdict(int); vm = defaultdict(set)
    for item in accuracy_d:
        v = item.get("verdict",""); vc[v]+=1; vm[v].add(item.get("engine",""))
    hall_map = {"incorrect":"Outdated third-party blog or comparison article",
                "outdated":"Cached older snapshot still indexed by LLM",
                "missing":"No structured FAQ / schema markup for this topic",
                "hallucination":"Ambiguous brand mention in competitor round-up"}
    hallucinations = [{"type":v.capitalize(),"freq":vc[v],"models":", ".join(sorted(vm[v])) or "\u2014","source":hall_map.get(v,"Unknown")}
                      for v in ["incorrect","outdated","missing","hallucination"] if vc[v]>0]

    prompt_coverage = []
    for cat,qs in cat_to_qs.items():
        ap=rc=ct=0
        for eng in eng_used:
            for q in qs:
                pair=(eng,q)
                if pair in brand_appear.get(primary,set()): ap+=1
                if pair in brand_rec_keys.get(primary,set()): rc+=1
                key=f"{eng}||{q}"
                if key in sources_d and any(primary_token in s.get("domain","").lower() for s in sources_d[key]): ct+=1
        tot=len(qs)*len(eng_used)
        score = round((ap*0.4+rc*0.4+ct*0.2)/tot*100) if tot>0 else 0
        # examples: prefer curated ones for the fixed set, else first 2 from this run
        examples = qs[:2]   # real questions from THIS run — industry-correct for any brand
        prompt_coverage.append({"category":cat,"score":score,"examples":examples})
    prompt_coverage.sort(key=lambda x:-x["score"])

    # ── Battle cards ──────────────────────────────────────────────────────
    # "Exact prompts where competitors consistently outrank ixigo" (req doc).
    # Aggregate recommendation positions per question across engines, find the
    # winning competitor, and quantify the gap + influencing sources.
    per_q      = defaultdict(lambda: defaultdict(list))  # q -> brand -> [positions]
    per_q_engs = defaultdict(set)
    # q_to_cat already derived from this run's prompts above
    for key,info in rec_data.items():
        parts = key.split("||")
        if len(parts)<3 or not isinstance(info,dict): continue
        eng,q,brand = parts[0],parts[1],canon_brand(parts[2])
        per_q_engs[q].add(eng)
        if info.get("recommended"):
            pos = info.get("position")
            per_q[q][brand].append(pos if isinstance(pos,int) and pos>0 else 4)

    battle_cards = []
    for q,brands in per_q.items():
        scores = {b:(sum(p)/len(p),len(p)) for b,p in brands.items() if p}  # brand->(avg_pos,#engines)
        if not scores: continue
        winner = min(scores, key=lambda b:(scores[b][0],-scores[b][1]))
        if winner==primary: continue
        ix = scores.get(primary)
        # qualifies only if the primary brand is absent, or ranked strictly worse
        if ix and ix[0]<=scores[winner][0]: continue
        doms=[]
        for eng in per_q_engs[q]:
            for s in sources_d.get(f"{eng}||{q}",[]):
                d=s.get("domain","")
                if d and d not in doms: doms.append(d)
        win_eng = scores[winner][1]
        reason  = f"{winner} recommended first by {win_eng} engine(s); "
        reason += f"{primary} not recommended here" if not ix else f"{primary} trails at ~rank {round(ix[0])}"
        reason += f". Answers lean on {', '.join(doms[:3])}." if doms else "."
        lift = min(4+win_eng*2, 15) if not ix else min(win_eng*2, 8)
        battle_cards.append({
            "question":q,"category":q_to_cat.get(q,""),"winner":winner,
            "ixigo_position":("—" if not ix else round(ix[0])),
            "reason":reason,"lift":lift,"missing":not ix,
        })
    battle_cards.sort(key=lambda b:(not b["missing"],-b["lift"]))

    return {
        "kpis":kpis,"appearance_vs":appearance_vs,"sov":sov,
        "position_dist":position_dist,"avg_position":avg_position,
        "citations":citations,"missing_cites":missing_cites,
        "hallucinations":hallucinations,"accuracy_data":accuracy_d,
        "prompt_coverage":prompt_coverage,"content_fit":content_fit,
        "source_influence":source_influence,"battle_cards":battle_cards,
        "total_answers":total_ans,"total_prompts":total_prompts,
        "engines_used":eng_used,"run_label":run.get("label","Run 1"),
        "primary":primary,"compare_brands":compare_brands,
        "faq_suggestions":[q for c in ("Trust","Comparison","Commercial","Brand")
                           for q in cat_to_qs.get(c,[])][:6],
    }

# ───────────────────────────────────────────────────────────────────────────
# HTML HELPERS
# ───────────────────────────────────────────────────────────────────────────
def panel(title:str, sub:str, body:str) -> str:
    t = f'<div class="pt">{title}</div>' if title else ""
    s = f'<div class="ps">{sub}</div>' if sub else ""
    return f'<div class="panel">{t}{s}{body}</div>'

def bars(items:list, max_val:float, suffix:str="") -> str:
    h=""
    for item in items:
        name = item.get("name",item.get("domain",""))
        val  = item.get("value",item.get("weight",item.get("freq",0)))
        us   = item.get("is_us",False)
        pct  = (val/max(max_val,1))*100
        fc   = "var(--signal)" if us else "#2d3a54"
        lc   = "bl us" if us else "bl"
        vc   = "bv us" if us else "bv"
        h   += f'<div class="br"><span class="{lc}" title="{name}">{name}</span><div class="bt"><div class="bf" style="width:{pct:.1f}%;background:{fc}"></div></div><span class="{vc}">{val}{suffix}</span></div>'
    return h

def pill(text:str, tone:str="d") -> str:
    cls = {"s":"ps-","a":"pa-","r":"pr-"}.get(tone,"pd-")
    return f'<span class="pill {cls}">{text}</span>'

def live_badge() -> str:
    return '<span class="pill ps-"><span class="dot"></span>live \u00b7 refreshed today</span>'

# ───────────────────────────────────────────────────────────────────────────
# TAB RENDERERS
# ───────────────────────────────────────────────────────────────────────────
def tab_overview(m:dict):
    kpis = m["kpis"]
    cols = st.columns(4)
    for col,k in zip(cols,kpis):
        delta = k.get("delta")
        dh=""
        if delta is not None:
            good = (delta<0) if k.get("is_risk") else (delta>0)
            arrow="\u25b2" if delta>=0 else "\u25bc"
            cls="ku" if good else "kd"
            dh=f'<span class="{cls}">{arrow}{abs(delta)}pp</span>'
        vc="kv risk" if k.get("is_risk") else "kv"
        col.markdown(f'<div class="kc"><div class="kl">{k["label"]}</div><div style="display:flex;align-items:baseline;gap:10px"><span class="{vc}">{k["value"]}{k["unit"]}</span>{dh}</div></div>',unsafe_allow_html=True)

    st.markdown("<div style='height:14px'></div>",unsafe_allow_html=True)
    c1,c2=st.columns([1.4,1])
    with c1:
        av=m["appearance_vs"]; mx=max((x["value"] for x in av),default=1)
        st.markdown(panel("Appearance rate vs. competitor set","% of prompts where the brand appears at all",bars(av,mx,"%")),unsafe_allow_html=True)
    with c2:
        sv=m["sov"]; mx=max((x["value"] for x in sv),default=1)
        note=""; top=max(sv,key=lambda x:x["value"],default=None) if sv else None
        ixs=next((s for s in sv if s["is_us"]),None)
        if top and ixs:
            note=f'<hr style="border:none;border-top:1px solid var(--border-s);margin:14px 0"><p class="rd">{top["name"]} leads recommendation share. {m["primary"]} holds {ixs["value"]}% AI share of voice.</p>'
        st.markdown(panel("AI share of voice","Recommendation share across all engines",bars(sorted(sv,key=lambda x:-x["value"]),mx,"%")+note),unsafe_allow_html=True)

def tab_position(m:dict):
    import plotly.graph_objects as go
    pd=m["position_dist"]; ap=m["avg_position"]
    c1,c2=st.columns([1.3,1])
    with c1:
        fig=go.Figure()
        _cbrands=m.get("compare_brands") or ([PRIMARY]+[b for b in BRANDS if b!=PRIMARY][:2])
        _palette=["#3fd7c4","#5b6b8c","#3a4358"]
        bc={b:_palette[i] for i,b in enumerate(_cbrands)}
        for brand,color in bc.items():
            fig.add_trace(go.Bar(name=brand,x=[d["position"] for d in pd],y=[d.get(brand,0) for d in pd],
                marker_color=color,marker_line_width=0))
        fig.update_layout(barmode="group",plot_bgcolor="#111621",paper_bgcolor="#111621",
            font=dict(family="IBM Plex Mono,monospace",color="#a8b4c8",size=11),
            margin=dict(l=0,r=0,t=10,b=0),height=260,
            legend=dict(font=dict(size=11,color="#a8b4c8"),bgcolor="rgba(0,0,0,0)"),
            xaxis=dict(tickfont=dict(color="#a8b4c8",size=12),gridcolor="#1b2233",linecolor="#232b3d"),
            yaxis=dict(tickfont=dict(color="#6b7a96",size=11),gridcolor="#1b2233",linecolor="rgba(0,0,0,0)"))
        st.markdown(f'<div class="panel"><div class="pt">Recommendation position distribution</div><div class="ps">How often {m["primary"]} vs. rivals land in each rank, by count</div>',unsafe_allow_html=True)
        st.plotly_chart(fig,use_container_width=True,config={"displayModeBar":False})
        st.markdown('</div>',unsafe_allow_html=True)
    with c2:
        rh=""
        for item in ap:
            us=item["is_us"]; rc="rr us" if us else "rr"; nc="rn us" if us else "rn"; vc="rv us" if us else "rv"
            rh+=f'<div class="{rc}"><span class="{nc}">{item["name"]}</span><span class="{vc}">{item["avg"]:.1f}</span></div>'
        ixigo_avg=next((x["avg"] for x in ap if x["is_us"]),None)
        note=f'<hr style="border:none;border-top:1px solid var(--border-s);margin:14px 0"><p class="rd">{m["primary"]} averages rank <strong style="color:var(--text)">{ixigo_avg}</strong> when recommended. Most upside is in converting 2nd-place mentions to 1st.</p>' if ixigo_avg else ""
        st.markdown(panel("Average recommendation rank","Lower is better",rh+note),unsafe_allow_html=True)

def tab_citations(m:dict):
    cits=m["citations"]; miss=m["missing_cites"]
    c1,c2=st.columns([1.5,1])
    with c1:
        total=max(sum(c["freq"] for c in cits),1)
        rows=f'<div class="th" style="display:grid;grid-template-columns:1fr 70px 50px"><span>DOMAIN</span><span style="text-align:right">CITES</span><span style="text-align:right">SHARE</span></div>'
        for c in cits:
            dc="tc us" if c["is_us"] else "tc"
            sc="tn us" if c["is_us"] else "tn"
            dot='<span style="width:6px;height:6px;border-radius:50%;background:var(--signal);display:inline-block"></span>' if c["is_us"] else ""
            rows+=f'<div class="tr" style="display:grid;grid-template-columns:1fr 70px 50px"><span class="{dc}">{dot}{c["domain"]}</span><span class="tn" style="text-align:right">{c["freq"]}</span><span class="{sc}" style="text-align:right">{c["share"]}%</span></div>'
        st.markdown(panel("Citation share by source domain",f"Which domains LLMs draw on when discussing {INDUSTRY}",rows),unsafe_allow_html=True)
    with c2:
        if miss:
            mi="".join(f'<div class="mi"><span style="color:var(--amber);flex-shrink:0">\u2197</span><span>{x}</span></div>' for x in miss)
        else:
            mi='<div style="font-size:13px;color:var(--muted)">No major citation gaps detected in this run.</div>'
        st.markdown(panel("Missing citations to acquire",f"Gaps where competitors get referenced and {m['primary']} doesn't",mi),unsafe_allow_html=True)

def tab_accuracy(m:dict):
    hall=m["hallucinations"]; acc=m["accuracy_data"]
    if m.get("primary","ixigo").lower()!="ixigo":
        st.markdown(f'<div class="panel"><div class="es"><div style="font-size:36px;margin-bottom:12px">\U0001f6e1</div><div class="et">Accuracy fact-checking is configured for {PRIMARY}</div><div class="eu">The ground-truth fact set is defined for {PRIMARY} only, so hallucination/accuracy analysis runs for {PRIMARY}. Switch the focus brand back to {PRIMARY} to see this view. (All other tabs work for {m["primary"]}.)</div></div></div>',unsafe_allow_html=True)
        return
    if not hall and not acc:
        st.markdown(f'<div class="panel"><div class="es"><div style="font-size:36px;margin-bottom:12px">\u2705</div><div class="et">No claims analysed yet</div><div class="eu">Run the analysis to see accuracy fact-checks for {PRIMARY}.</div></div></div>',unsafe_allow_html=True)
        return
    rows=f'<div class="th" style="display:grid;grid-template-columns:1.1fr 60px 1fr 1.3fr"><span>TYPE</span><span style="text-align:right">FREQ</span><span>MODELS AFFECTED</span><span>SOURCE CAUSING ERROR</span></div>'
    for h in hall:
        fc_color="color:var(--rose)" if h["freq"]>10 else "color:var(--amber)"
        rows+=f'<div class="tr" style="display:grid;grid-template-columns:1.1fr 60px 1fr 1.3fr;gap:8px;align-items:start"><span style="font-size:13px;color:var(--text)">{h["type"]}</span><span style="text-align:right;font-family:var(--mono);font-size:13px;{fc_color}">{h["freq"]}</span><span class="ts">{h["models"]}</span><span class="ts">{h["source"]}</span></div>'
    st.markdown(panel("Hallucination report",f"Where LLMs get {m['primary']}-related facts wrong, and why",rows),unsafe_allow_html=True)
    if acc:
        vc={"correct":("\u2705","var(--green)","#1a3a22"),"incorrect":("\u274c","var(--rose)","#3a1a22"),"hallucination":("\U0001f6a8","var(--rose)","#3a1a22"),"outdated":("\u23f0","var(--amber)","#3a2a13"),"missing":("\u26a0\ufe0f","var(--amber)","#3a2a13")}
        for a in acc[:10]:
            v=a.get("verdict","correct"); icon,color,bg=vc.get(v,("\u2139\ufe0f","var(--muted)","var(--panel2)"))
            eng=a.get("engine",""); ec=ENGINES.get(eng,{}).get("color","var(--muted)")
            st.markdown(f'<div style="background:{bg};border:1px solid {color}33;border-radius:10px;padding:12px 16px;margin-bottom:8px"><div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:6px"><span style="background:{bg};color:{color};border:1px solid {color}55;padding:2px 10px;border-radius:5px;font-size:11px;font-family:var(--mono);font-weight:700">{icon} {v.upper()}</span><span style="font-size:12px;color:{ec};font-weight:600;font-family:var(--mono)">{eng}</span></div><div style="font-size:13.5px;font-weight:600;color:var(--text);margin-bottom:4px">{a.get("claim","")}</div><div style="font-size:13px;color:var(--muted);line-height:1.5">{a.get("detail","")}</div><div style="font-size:11px;color:var(--faint);margin-top:6px;font-style:italic">Q: "{a.get("question","")[:80]}"</div></div>',unsafe_allow_html=True)

def tab_coverage(m:dict):
    import plotly.graph_objects as go
    cov=m["prompt_coverage"]
    cats=[x["category"] for x in cov]+[cov[0]["category"]] if cov else []
    scores=[x["score"] for x in cov]+[cov[0]["score"]] if cov else []
    c1,c2=st.columns([1,1.1])
    with c1:
        fig=go.Figure()
        fig.add_trace(go.Scatterpolar(r=scores,theta=cats,fill="toself",name=m.get("primary","ixigo"),
            line=dict(color="#3fd7c4",width=2),fillcolor="rgba(63,215,196,0.12)"))
        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True,range=[0,100],tickfont=dict(size=10,color="#6b7a96"),gridcolor="#1b2233",linecolor="#1b2233"),
                       angularaxis=dict(tickfont=dict(size=11,color="#a8b4c8"),gridcolor="#1b2233",linecolor="#1b2233"),bgcolor="#111621"),
            paper_bgcolor="#111621",plot_bgcolor="#111621",
            font=dict(family="IBM Plex Mono,monospace",color="#a8b4c8"),
            margin=dict(l=20,r=20,t=30,b=20),height=290,showlegend=False)
        st.markdown('<div class="panel"><div class="pt">Visibility score by prompt category</div>',unsafe_allow_html=True)
        st.plotly_chart(fig,use_container_width=True,config={"displayModeBar":False})
        st.markdown('</div>',unsafe_allow_html=True)
    with c2:
        rows=""
        for p in cov:
            s=p["score"]
            sc="cs hi" if s>=50 else ("cs md" if s>=30 else "cs lo")
            bc="var(--signal)" if s>=50 else ("var(--amber)" if s>=30 else "var(--rose)")
            eg=p["examples"][0] if p.get("examples") else ""
            rows+=f'<div class="ce"><div class="ch"><span class="cc">{p["category"]}</span><span class="{sc}">{s}</span></div><div class="ct"><div class="cf" style="width:{s}%;background:{bc}"></div></div><div class="cg">e.g. "{eg}"</div></div>'
        gaps=[p for p in cov if p["score"]<35]
        gp="".join(f'<span class="pill {"pa-" if p["score"]<25 else "pr-"}" style="margin:3px">{p["category"]} \u2014 low visibility</span>' for p in gaps)
        st.markdown(panel("Category breakdown","Score = appear + recommended + cited across all prompts",rows+(f'<div style="margin-top:14px">{gp}</div>' if gp else "")),unsafe_allow_html=True)

def tab_content_fit(m:dict):
    cf=m.get("content_fit",[])
    _pt=m.get("primary","ixigo").lower().split()[0]
    # FAQ suggestions come from THIS run's Trust/Comparison/Commercial questions
    faq=m.get("faq_suggestions",[])[:6]
    if cf:
        rows=f'<div class="th" style="display:grid;grid-template-columns:0.9fr 1.3fr 1.3fr"><span>CATEGORY</span><span>PATTERN CITED</span><span>GAP ON {_pt.upper()}.COM</span></div>'
        for c in cf:
            rows+=f'<div class="tr" style="display:grid;grid-template-columns:0.9fr 1.3fr 1.3fr;gap:8px"><span style="font-size:13px;color:var(--text)">{c["category"]}</span><span class="ts">{c["pattern"]}</span><span class="tw">{c["gap"]}</span></div>'
        st.markdown(panel("Content-answer fit scorecard",f"What structures get cited, and where {m.get('primary','ixigo')}'s content doesn't match",rows),unsafe_allow_html=True)
    else:
        st.markdown('<div class="panel"><div class="pt">Content-answer fit scorecard</div><div class="ps">Run analysis to generate content-fit insights from real answers.</div><div style="font-size:13px;color:var(--muted)">Content-fit analysis synthesises real answers across 6 prompt categories to identify what content formats LLMs cite most.</div></div>',unsafe_allow_html=True)
    fi="".join(f'<div class="fi"><span style="color:var(--signal);font-size:13px">\u203a</span>{q}</div>' for q in faq) if faq else '<div style="font-size:13px;color:var(--muted)">Run analysis to generate FAQ suggestions.</div>'
    st.markdown(panel("FAQs that should be created","Prompt-shaped content gaps — ready to brief to content team",fi),unsafe_allow_html=True)

def tab_influence(m:dict):
    inf=m["source_influence"]
    if not inf:
        st.markdown('<div class="panel"><div class="es"><div style="font-size:36px">\U0001f517</div><div class="et" style="margin-top:12px">No source data yet</div><div class="eu">Run analysis to see which domains most influence LLM answers.</div></div></div>',unsafe_allow_html=True)
        return
    mx=max(s["weight"] for s in inf) or 1
    rows=""
    for i,s in enumerate(inf):
        us=s["is_us"]; dc="id us" if us else "id"; fc="var(--signal)" if us else "#2d3a54"; pct=s["weight"]/mx*100
        rows+=f'<div class="ir"><div class="ib">{i+1}</div><div class="im"><div class="{dc}">{s["domain"]}</div><div class="in">{s["note"]}</div></div><div class="it"><div class="bf" style="width:{pct:.1f}%;height:6px;background:{fc};border-radius:4px"></div></div><div class="iv">{s["weight"]}</div></div>'
    st.markdown(panel("Which sources most strongly steer LLM outputs","Weighted influence over recommendations, position, and trust framing",rows),unsafe_allow_html=True)

def tab_actions(m:dict):
    # Data-driven: initiatives target the weakest prompt categories from THIS run,
    # so recommendations line up with the battle cards below.
    from collections import Counter
    cov = {p["category"]: p["score"] for p in m.get("prompt_coverage", [])}
    bc  = m.get("battle_cards", [])
    _p  = m.get("primary", PRIMARY)
    top_rivals = [w for w,_ in Counter(b.get("winner","") for b in bc).most_common(2) if w]
    rival_str  = " / ".join(top_rivals) if top_rivals else " / ".join([b for b in BRANDS if b!=_p][:2])
    # Industry-appropriate initiative templates come from the brand config.
    TEMPLATES = CFG.get("initiatives", {})
    initiatives=[]
    for cat,score in sorted(cov.items(), key=lambda x:x[1]):   # weakest category first
        if cat not in TEMPLATES: continue
        title,effort,conf = TEMPLATES[cat]
        title = title.replace("{primary}", _p).replace("{rivals}", rival_str)
        lift = max(4, min(round((70-score)/4), 15))
        initiatives.append({"title":title,"metric":cat,"lift":lift,"effort":effort,"confidence":conf})
    cite_kpi = next((k["value"] for k in m.get("kpis",[]) if k.get("key")=="cite"), None)
    if cite_kpi is not None and cite_kpi < 15:
        initiatives.append({"title":"Acquire citations on high-authority domains (Wikipedia, forums, press, YouTube)","metric":"Citation share","lift":6,"effort":"Low","confidence":"Medium"})
    initiatives = sorted(initiatives, key=lambda x:-x["lift"])[:6]
    if not initiatives:
        initiatives=[{"title":"Run a full analysis to generate initiatives","metric":"—","lift":0,"effort":"—","confidence":"—"}]
    rows=f'<div class="th" style="display:grid;grid-template-columns:1.6fr 1fr 80px 80px 90px"><span>INITIATIVE</span><span>MOVES METRIC</span><span style="text-align:right">LIFT</span><span style="text-align:right">EFFORT</span><span style="text-align:right">CONFIDENCE</span></div>'
    for r in initiatives:
        ec="ps-" if r["effort"]=="Low" else "pd-"; cc="ps-" if r["confidence"]=="High" else "pa-"
        rows+=f'<div class="tr" style="display:grid;grid-template-columns:1.6fr 1fr 80px 80px 90px;gap:8px;align-items:center"><span style="font-size:13px;color:var(--text)">{r["title"]}</span><span class="ts">{r["metric"]}</span><span style="text-align:right;font-family:var(--mono);font-size:13px;color:var(--signal)">+{r["lift"]}%</span><span style="text-align:right"><span class="pill {ec}">{r["effort"]}</span></span><span style="text-align:right"><span class="pill {cc}">{r["confidence"]}</span></span></div>'
    st.markdown(panel("Recommended initiatives","Ranked by expected visibility lift",rows),unsafe_allow_html=True)
    bc=m.get("battle_cards",[])
    if bc:
        _p=m.get("primary","ixigo")
        bh="".join(f'<div class="bc"><div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:8px"><div class="bq">"{b.get("question","")}"</div><span class="pill ps-">+{b.get("lift",5)}% if closed</span></div><div class="bm"><span>Winner: <strong style="color:var(--rose)">{b.get("winner","?")}</strong></span><span>{_p}: <strong style="color:var(--text)">#{b.get("ixigo_position","?")}</strong></span></div><div class="by">{b.get("reason","Analysis pending.")}</div></div>' for b in bc[:4])
        st.markdown(panel("Battle cards",f"Exact prompts where competitors consistently outrank {_p}",bh),unsafe_allow_html=True)
    else:
        st.markdown('<div class="panel"><div class="pt">Battle cards</div><div class="ps">Exact prompts where competitors consistently outrank the focus brand</div><div style="font-size:13px;color:var(--muted)">Battle cards are synthesised after comparing how each engine ranks brands across all 30 prompts. They appear automatically after the first full run.</div></div>',unsafe_allow_html=True)

# ───────────────────────────────────────────────────────────────────────────
# Q&A & SOURCES  — raw prompts, answers, and cited sources, with Excel export
# ───────────────────────────────────────────────────────────────────────────
def build_qa_rows(run:dict) -> list:
    """One row per (question, engine): the prompt, the verbatim answer, and the
    sources the analysis extracted from it. This is the raw data behind every
    chart — nothing derived."""
    answers = run.get("answers",{})
    sources = run.get("sources",{})
    pused = run.get("prompts_used") or ALL_PROMPTS
    run_pairs = [(p[0],p[1]) for p in pused if isinstance(p,(list,tuple)) and len(p)>=2] or list(ALL_PROMPTS)
    q_to_cat = {q:c for c,q in run_pairs}
    engines = run.get("engines_used", list(ENGINES.keys()))
    rows=[]
    seen=set()
    # preserve this run's prompt order, then any extras present in answers
    base_qs=[q for _,q in run_pairs]
    ordered_qs=base_qs+[k.split("||",1)[1] for k in answers if k.split("||",1)[1] not in set(base_qs)]
    for q in ordered_qs:
        if q in seen: continue
        seen.add(q)
        for eng in engines:
            key=f"{eng}||{q}"
            if key not in answers: continue
            ans=answers.get(key,"") or ""
            srcs=sources.get(key,[])
            doms="; ".join(sorted({s.get("domain","") for s in srcs if s.get("domain")}))
            urls="; ".join(sorted({s.get("url","") for s in srcs if s.get("url")}))
            rows.append({
                "Category": q_to_cat.get(q,""),
                "Question": q,
                "Engine": eng,
                "Model": ENGINES.get(eng,{}).get("model",""),
                "Answer": ans,
                "Source domains": doms,
                "Source URLs": urls,
            })
    return rows

def tab_qa(run:dict):
    import pandas as pd, io
    rows=build_qa_rows(run)
    if not rows:
        st.markdown('<div class="panel"><div class="es"><div style="font-size:36px">\U0001f5c2</div><div class="et" style="margin-top:12px">No answers yet</div><div class="eu">Run an analysis to populate questions, answers and sources.</div></div></div>',unsafe_allow_html=True)
        return
    df=pd.DataFrame(rows)
    n_src=sum(1 for r in rows if r["Source domains"])
    src=run.get("prompt_source","fixed benchmark")
    kws=run.get("trend_keywords") or []
    prov=f'<div style="margin-bottom:12px"><span class="pill ps-">prompt set: {src}</span>'
    if kws:
        prov+=f'<div style="font-size:12px;color:var(--muted);margin-top:8px;line-height:1.6">Generated from live Google Trends keywords: '+", ".join(f'<span style="color:var(--text2)">{k}</span>' for k in kws[:14])+'</div>'
    prov+='</div>'
    st.markdown(panel("Questions, answers & sources",
        f"Every prompt, each engine's verbatim answer, and the sources cited — {len(df)} rows, {n_src} with citations. The raw data behind all charts.",prov),unsafe_allow_html=True)

    # download buttons (Excel .xlsx + CSV)
    label=run.get("label","run").replace(" ","_").replace("·","").replace("__","_")
    xbuf=io.BytesIO()
    with pd.ExcelWriter(xbuf, engine="openpyxl") as xw:
        df.to_excel(xw, index=False, sheet_name="Q&A and Sources")
    c1,c2,_=st.columns([1,1,3])
    with c1:
        st.download_button("⬇  Download Excel (.xlsx)", data=xbuf.getvalue(),
            file_name=f"aeo_qa_sources_{label}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True)
    with c2:
        st.download_button("⬇  Download CSV", data=df.to_csv(index=False).encode("utf-8"),
            file_name=f"aeo_qa_sources_{label}.csv", mime="text/csv",
            use_container_width=True)

    # on-screen table (answers truncated for readability; full text is in the download)
    disp=df.copy()
    disp["Answer"]=disp["Answer"].str.slice(0,300)+disp["Answer"].apply(lambda t:"…" if len(t)>300 else "")
    st.dataframe(disp, use_container_width=True, hide_index=True, height=560)

# ───────────────────────────────────────────────────────────────────────────
# DATA RUNNER
# ───────────────────────────────────────────────────────────────────────────
def _analyze_cell(cat:str, q:str, eng:str) -> dict:
    """Fetch one answer and run the analysis passes on it. Thread-safe (each
    call builds its own API clients). Returns a partial-result dict."""
    ans = fetch_answer(eng, q)
    out = {"cat":cat,"q":q,"eng":eng,"answer":ans,
           "brand_mentions":{},"recommendations":{},"sources":[],"accuracy":[]}
    if ans and not ans.startswith("__ERROR__"):
        out["brand_mentions"]=detect_brand_mentions(ans)
        out["recommendations"]=analyze_rec_position(ans)
        out["sources"]=extract_sources(ans, eng)
        out["accuracy"]=check_accuracy(ans, q)
    return out

def run_analysis(engines_to_use:list, label:str, status, dynamic:bool=False, workers:int=6, dyn_mode:str="structured"):
    from concurrent.futures import ThreadPoolExecutor, as_completed
    data=load_data()

    # Prompt set: fixed benchmark, or generated live from Google Trends demand
    prompt_pairs=list(ALL_PROMPTS); trend_keywords=[]
    if hasattr(status, "__enter__"):
        status.__enter__()
    prog = st.progress(0, "Starting analysis\u2026"); log = st.empty()
    if dynamic:
        log.caption("\u2728 Fetching Google Trends keywords & generating questions\u2026")
        try:
            import dynamic_prompts as dp
            competitors=[b for b in BRANDS if b!=PRIMARY]
            prompts_dict, trend_keywords = dp.build_dynamic_prompts(
                PRIMARY, competitors, INDUSTRY, CFG["seeds"],
                CFG["rel_tokens"], CFG["block_tokens"], mode=dyn_mode)
            pp=[(cat,q) for cat,qs in prompts_dict.items() for q in qs]
            if pp: prompt_pairs=pp
        except Exception as e:
            log.caption(f"\u26a0 Dynamic generation failed ({e}); using fixed benchmark.")

    run={"run_id":datetime.now().isoformat(),"label":label,"engines_used":engines_to_use,
         "prompts_used":[[cat,q] for cat,q in prompt_pairs],
         "prompt_source":(f"dynamic · {dyn_mode} (Google Trends)" if dynamic and trend_keywords else "fixed benchmark"),
         "trend_keywords":[k.get("keyword") for k in trend_keywords],
         "answers":{},"brand_mentions":{},"recommendations":{},
         "sources":{},"accuracy":[],"content_fit":[],"battle_cards":[]}

    cells=[(cat,q,eng) for cat,q in prompt_pairs for eng in engines_to_use]
    total=len(cells); done=0
    abc=defaultdict(list)
    # Parallel fetch+analyse \u2014 this is the speed-up (vs the old sequential loop)
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs={ex.submit(_analyze_cell,c,q,e):(c,q,e) for c,q,e in cells}
        for fut in as_completed(futs):
            c,q,e=futs[fut]; done+=1
            prog.progress(min(done/total,0.99), f"[{done}/{total}] analysed {e}: {q[:40]}\u2026")
            try: cell=fut.result()
            except Exception: continue
            key=f"{e}||{q}"; run["answers"][key]=cell["answer"]
            if cell["answer"] and not cell["answer"].startswith("__ERROR__"): abc[c].append(cell["answer"])
            for brand,cnt in cell["brand_mentions"].items(): run["brand_mentions"][f"{e}||{q}||{brand}"]=cnt
            for brand,info in cell["recommendations"].items(): run["recommendations"][f"{e}||{q}||{brand}"]=info
            if cell["sources"]: run["sources"][key]=cell["sources"]
            for item in cell["accuracy"]: run["accuracy"].append({**item,"engine":e,"question":q,"category":c})

    prog.progress(0.99,"Synthesising content-answer fit\u2026"); log.caption("\U0001f9e0 Synthesising content-fit patterns\u2026")
    run["content_fit"]=synth_content_fit(dict(abc))
    prog.progress(1.0,"\u2705 Analysis complete!"); log.empty()
    data["runs"].append(run); save_data(data)
    try:
        st.session_state["active_run"]=run; st.session_state["metrics"]=compute_metrics(run)
        st.rerun()
    except Exception:
        pass


# ───────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ───────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(f'<div class="sb-logo"><div class="sb-icon"><span style="font-size:15px">{CFG["emoji"]}</span></div><div><div class="sb-name">{PRIMARY} \u00b7 {CFG["label"]}</div><div class="sb-tag">{CFG["tagline"]}</div></div></div>',unsafe_allow_html=True)
    st.markdown('<div class="sb-sec">SECTIONS</div>',unsafe_allow_html=True)
    selected=st.radio("nav",options=[n[0] for n in NAV],format_func=lambda x:next(n[1] for n in NAV if n[0]==x),label_visibility="collapsed")
    st.markdown("<div style='height:14px'></div>",unsafe_allow_html=True)
    st.markdown('<div class="sb-sec">FOCUS BRAND</div>',unsafe_allow_html=True)
    focus_brand=st.selectbox("Focus brand",options=BRANDS,index=BRANDS.index(PRIMARY),label_visibility="collapsed",
                             help="Re-pivot the whole dashboard to any brand. Same underlying data & analysis.")
    st.markdown("<div style='height:14px'></div>",unsafe_allow_html=True)
    saved=load_data()
    # DEMO_MODE (env AEO_DEMO_MODE=1) hides the run controls on public deploys so
    # visitors can view saved runs but can't trigger costly live API analyses.
    if not DEMO_MODE:
        st.markdown('<div class="sb-sec">RUN ANALYSIS</div>',unsafe_allow_html=True)
        engines_choice=st.multiselect("Engines",options=list(ENGINES.keys()),default=list(ENGINES.keys()),label_visibility="collapsed")
        # "Fixed benchmark" only for brands that define fixed prompts (ixigo);
        # other brands are dynamic-only, so no cross-industry questions can appear.
        _modes=(["Fixed benchmark"] if HAS_FIXED else [])+["Dynamic · structured (Trends)","Dynamic · organic (Trends)"]
        prompt_mode=st.radio("Prompt set",options=_modes,
                             label_visibility="collapsed",horizontal=False,
                             help="Dynamic = questions generated live from real Google Trends demand. (Fixed benchmark uses a curated set — ixigo only.)")
        run_lbl=st.text_input("Run label",value=f"Run {len(saved['runs'])+1}",label_visibility="collapsed")
        run_btn=st.button("\u25b6  Start Analysis",use_container_width=True)
    else:
        engines_choice=list(ENGINES.keys()); prompt_mode="Fixed benchmark"
        run_lbl=""; run_btn=False
    run_labels=[r.get("label",f"Run {i+1}") for i,r in enumerate(saved["runs"])]
    if run_labels:
        st.markdown("<div style='height:8px'></div>",unsafe_allow_html=True)
        st.markdown('<div class="sb-sec">SAVED RUNS</div>',unsafe_allow_html=True)
        sel_run_lbl=st.selectbox("Saved runs",options=run_labels,index=len(run_labels)-1,label_visibility="collapsed")
        sel_run_idx=run_labels.index(sel_run_lbl)
    else:
        sel_run_idx=None
    st.markdown(f'<div class="sb-ft">Prompts: 30 fixed &middot; 6 categories<br>Engines: {", ".join(list(ENGINES.keys()))}<br>Analysis: Claude Haiku passes</div>',unsafe_allow_html=True)

# ───────────────────────────────────────────────────────────────────────────
# SESSION STATE & RUN TRIGGER
# ───────────────────────────────────────────────────────────────────────────
# Active run follows the sidebar selection; metrics are recomputed every render
# for the chosen run + focus brand (compute_metrics is cheap, pure computation).
if saved["runs"] and sel_run_idx is not None:
    st.session_state["active_run"]=saved["runs"][sel_run_idx]
else:
    st.session_state["active_run"]=None
active_run=st.session_state.get("active_run")
st.session_state["metrics"]=compute_metrics(active_run, focus_brand) if active_run else None

# ───────────────────────────────────────────────────────────────────────────
# MAIN CONTENT
# ───────────────────────────────────────────────────────────────────────────
st.markdown('<div class="main-pad">',unsafe_allow_html=True)

tab_label = next(n[1] for n in NAV if n[0]==selected)
_competitors=", ".join(b for b in BRANDS if b!=focus_brand)
st.markdown(f'''<div class="pg-hdr">
  <div>
    <div class="pg-title">{tab_label}</div>
    <div class="pg-sub">Tracking <strong style="color:var(--signal)">{focus_brand}</strong> visibility across AI answer engines vs. {_competitors}</div>
  </div>
  {live_badge()}
</div>''',unsafe_allow_html=True)

# ── Run trigger ──────────────────────────────────────────────────────────
if run_btn:
    if not engines_choice:
        st.warning("Select at least one engine.")
    else:
        status=st.status("Running AEO analysis\u2026",expanded=True)
        run_analysis(engines_choice,run_lbl,status,dynamic=(prompt_mode.startswith("Dynamic")),
                     dyn_mode=("organic" if "organic" in prompt_mode else "structured"))

# ── Render active tab ─────────────────────────────────────────────────────
m=st.session_state.get("metrics")

if m is None:
    st.markdown('''<div class="panel"><div class="es">
      <div style="font-size:48px;margin-bottom:16px">\u2708\ufe0f</div>
      <div class="et">No data yet</div>
      <div class="eu">Select engines in the sidebar and click <strong>Start Analysis</strong> to run the first AEO scan across 30 fixed prompts and 4 AI engines.</div>
    </div></div>''',unsafe_allow_html=True)
else:
    if selected=="overview":   tab_overview(m)
    elif selected=="position": tab_position(m)
    elif selected=="citations":tab_citations(m)
    elif selected=="accuracy": tab_accuracy(m)
    elif selected=="coverage": tab_coverage(m)
    elif selected=="content":  tab_content_fit(m)
    elif selected=="influence":tab_influence(m)
    elif selected=="actions":  tab_actions(m)
    elif selected=="qa":       tab_qa(st.session_state.get("active_run",{}) or {})

    run=st.session_state.get("active_run",{})
    if run:
        ts=run.get("run_id","")[:19].replace("T"," ")
        eng_str=", ".join(run.get("engines_used",[]))
        n_a=m.get("total_answers",0); n_p=m.get("total_prompts",0)
        st.markdown(f'<div class="run-ft"><span>\U0001f4c5 {run.get("label","Run")} &middot; {ts}</span><span>Engines: {eng_str}</span><span>{n_a}/{n_p} answers collected</span></div>',unsafe_allow_html=True)

st.markdown('</div>',unsafe_allow_html=True)
