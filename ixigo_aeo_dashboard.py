# -*- coding: utf-8 -*-
"""
ixigo AEO Intelligence Dashboard — Demo Edition
Flight Booking & Air Travel · India
All data is pre-generated for demo purposes (no API keys required).
"""

import streamlit as st
from datetime import datetime

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ixigo · AEO Intelligence Dashboard",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────────────────────
# CSS DESIGN SYSTEM
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap');

:root {
  --bg: #f0f2ff;
  --surface: #ffffff;
  --surface2: #f7f8ff;
  --text: #1a1a2e;
  --text2: #3d3d6b;
  --muted: #8888bb;
  --border: rgba(99,88,255,.15);
  --purple: #6358ff;
  --teal: #0ea5e9;
  --pink: #ec4899;
  --orange: #f97316;
  --green: #10b981;
  --yellow: #f59e0b;
  --red: #ef4444;
  --ixigo-orange: #ff6b00;
  --grad1: linear-gradient(135deg,#6358ff,#a855f7);
  --grad-ixigo: linear-gradient(135deg,#ff6b00,#ff9d00);
}

html,body,[class*="css"] {
  font-family: 'Plus Jakarta Sans', sans-serif;
  background: var(--bg);
  color: var(--text);
}
/* Belt-and-suspenders: config.toml handles this natively (toolbarMode=viewer) */
#MainMenu, footer, header { display: none !important; }
[data-testid="stSidebarCollapseButton"] { display: none !important; }
.block-container{padding-top:1.2rem;padding-bottom:2rem;max-width:1440px;}

.hero {
  background: linear-gradient(135deg,#1a1a2e 0%,#16213e 40%,#0f3460 100%);
  border-radius:20px; padding:2rem 2.6rem; margin-bottom:1.4rem;
  position:relative; overflow:hidden;
  box-shadow:0 8px 40px rgba(99,88,255,.3);
  border: 1px solid rgba(255,107,0,.3);
}
.hero::before {
  content:''; position:absolute; top:-80px; right:-80px;
  width:320px; height:320px;
  background:radial-gradient(circle,rgba(255,107,0,.18) 0%,transparent 65%);
  border-radius:50%;
}
.hero h1 {
  font-family:'Syne',sans-serif; font-weight:800; font-size:2.1rem;
  margin:0 0 .3rem; color:#fff; text-shadow:0 2px 12px rgba(0,0,0,.3);
}
.hero p{color:rgba(255,255,255,.75);font-size:.93rem;margin:0;line-height:1.6;}
.hero-badge {
  display:inline-flex; align-items:center; gap:6px;
  background:rgba(255,107,0,.2); border:1px solid rgba(255,107,0,.5);
  color:#ff9d00; padding:4px 14px; border-radius:20px; font-size:.68rem;
  font-weight:700; letter-spacing:.1em; text-transform:uppercase; margin-bottom:.8rem;
}
.hero-tag {
  display:inline-block;
  background:rgba(255,255,255,.1); border:1px solid rgba(255,255,255,.2);
  color:rgba(255,255,255,.8); padding:2px 10px; border-radius:12px;
  font-size:.68rem; font-weight:600; margin-right:4px; margin-top:6px;
}

section[data-testid="stSidebar"] {
  background: linear-gradient(180deg,#1e1b4b 0%,#0f3460 100%) !important;
  border-right:none !important;
  box-shadow: 4px 0 24px rgba(99,88,255,.25);
}
section[data-testid="stSidebar"] * {color:#e2e8f0 !important;}
section[data-testid="stSidebar"] [data-baseweb="select"] > div {
  background:rgba(255,255,255,.08) !important;
  border:1px solid rgba(255,255,255,.15) !important;
  color:#fff !important; border-radius:9px !important;
}
.stl {
  font-family:'Syne',sans-serif; font-size:.62rem; font-weight:700;
  letter-spacing:.14em; text-transform:uppercase;
  color:rgba(255,157,0,1) !important; margin:.9rem 0 .35rem;
}

.kpi-card {
  background:#fff; border-radius:18px; padding:1.2rem 1.3rem;
  box-shadow:0 2px 20px rgba(99,88,255,.1);
  border:1px solid rgba(99,88,255,.1);
  transition:transform .15s,box-shadow .15s;
}
.kpi-card:hover{transform:translateY(-3px);box-shadow:0 8px 28px rgba(99,88,255,.18);}
.kpi-num {
  font-family:'Syne',sans-serif; font-size:2.2rem; font-weight:800;
  line-height:1; margin-bottom:4px;
}
.kpi-label{color:var(--muted);font-size:.72rem;font-weight:600;letter-spacing:.04em;}
.kpi-delta {
  font-size:.73rem; font-weight:700; margin-top:6px;
  display:inline-flex; align-items:center; gap:3px;
  padding:2px 8px; border-radius:10px;
}
.delta-up{background:rgba(16,185,129,.12);color:#059669;}
.delta-down{background:rgba(239,68,68,.1);color:#dc2626;}
.delta-flat{background:rgba(136,136,187,.1);color:var(--muted);}

.sec-card {
  background:#fff; border:1.5px solid rgba(99,88,255,.1);
  border-radius:18px; padding:1.3rem 1.5rem; margin-bottom:1rem;
  box-shadow:0 2px 14px rgba(99,88,255,.07);
}
.sec-title {
  font-family:'Syne',sans-serif; font-size:.75rem; font-weight:800;
  letter-spacing:.1em; text-transform:uppercase;
  background:var(--grad1); -webkit-background-clip:text; -webkit-text-fill-color:transparent;
  margin-bottom:1rem;
}
.sec-title-orange {
  font-family:'Syne',sans-serif; font-size:.75rem; font-weight:800;
  letter-spacing:.1em; text-transform:uppercase;
  background:var(--grad-ixigo); -webkit-background-clip:text; -webkit-text-fill-color:transparent;
  margin-bottom:1rem;
}

.bar-row{display:flex;align-items:center;gap:10px;margin-bottom:.5rem;}
.bar-lbl{font-size:.8rem;color:var(--text2);min-width:130px;max-width:160px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:500;}
.bar-lbl-wide{font-size:.8rem;color:var(--text2);min-width:175px;max-width:195px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:500;}
.bar-bg{flex:1;height:9px;background:rgba(99,88,255,.07);border-radius:5px;overflow:hidden;}
.bar-fill{height:100%;border-radius:5px;}
.bar-val{font-size:.76rem;color:var(--muted);min-width:38px;text-align:right;font-weight:700;}
.bar-pct{font-size:.76rem;color:var(--muted);min-width:44px;text-align:right;font-weight:700;}

.rank-badge {
  display:inline-flex; align-items:center; justify-content:center;
  width:24px; height:24px; border-radius:50%;
  font-family:'Syne',sans-serif; font-size:.65rem; font-weight:800;
}
.rank-1{background:linear-gradient(135deg,#f59e0b,#fbbf24);color:#1a1a2e;}
.rank-2{background:linear-gradient(135deg,#94a3b8,#cbd5e1);color:#1a1a2e;}
.rank-3{background:linear-gradient(135deg,#cd7c4b,#e8a87c);color:#fff;}
.rank-low{background:rgba(99,88,255,.12);color:#6358ff;}

.cov-pill {
  display:inline-flex; align-items:center; gap:5px;
  padding:4px 12px; border-radius:20px; font-size:.72rem; font-weight:700;
  border:1.5px solid;
}
.cov-strong{background:rgba(16,185,129,.1);border-color:rgba(16,185,129,.35);color:#059669;}
.cov-moderate{background:rgba(245,158,11,.1);border-color:rgba(245,158,11,.35);color:#b45309;}
.cov-weak{background:rgba(239,68,68,.08);border-color:rgba(239,68,68,.3);color:#dc2626;}
.cov-none{background:rgba(136,136,187,.08);border-color:rgba(136,136,187,.25);color:var(--muted);}

.aeo-table{width:100%;border-collapse:collapse;}
.aeo-table th {
  font-family:'Syne',sans-serif; font-size:.6rem; font-weight:800;
  letter-spacing:.1em; text-transform:uppercase; color:var(--muted);
  padding:.5rem .6rem; text-align:left; border-bottom:1.5px solid var(--border);
}
.aeo-table td{padding:.45rem .6rem;font-size:.8rem;color:var(--text2);border-bottom:1px solid rgba(99,88,255,.06);}
.aeo-table tr:last-child td{border-bottom:none;}
.aeo-table tr:hover td{background:rgba(99,88,255,.02);}
.ixigo-row td{color:var(--text) !important;font-weight:700;}

.acc-row{display:flex;align-items:center;gap:10px;margin-bottom:.6rem;}
.acc-lbl{font-size:.8rem;color:var(--text2);min-width:215px;font-weight:500;}
.acc-bg{flex:1;height:10px;background:rgba(99,88,255,.07);border-radius:5px;overflow:hidden;}
.acc-fill{height:100%;border-radius:5px;}
.acc-val{font-size:.78rem;font-weight:800;min-width:40px;text-align:right;}

.hall-chip {
  background:rgba(239,68,68,.05); border:1px solid rgba(239,68,68,.15);
  border-radius:10px; padding:.7rem 1rem; margin-bottom:.5rem;
}
.hall-type{font-size:.7rem;font-weight:800;color:#dc2626;letter-spacing:.06em;text-transform:uppercase;margin-bottom:3px;}
.hall-text{font-size:.82rem;color:var(--text2);line-height:1.5;}
.hall-meta{font-size:.68rem;color:var(--muted);margin-top:4px;}

.insight-card {
  background:linear-gradient(135deg,#f8f7ff,#f0f2ff);
  border:1.5px solid rgba(99,88,255,.15); border-radius:14px;
  padding:1rem 1.2rem; margin-bottom:.7rem;
}
.insight-card-orange {
  background:linear-gradient(135deg,#fff8f0,#fff3e8);
  border:1.5px solid rgba(255,107,0,.18); border-radius:14px;
  padding:1rem 1.2rem; margin-bottom:.7rem;
}
.insight-title{font-family:'Syne',sans-serif;font-size:.75rem;font-weight:800;color:#6358ff;letter-spacing:.06em;text-transform:uppercase;margin-bottom:4px;}
.insight-title-orange{font-family:'Syne',sans-serif;font-size:.75rem;font-weight:800;color:#ff6b00;letter-spacing:.06em;text-transform:uppercase;margin-bottom:4px;}
.insight-text{font-size:.85rem;color:var(--text2);line-height:1.6;}
.effort-badge{display:inline-block;padding:2px 9px;border-radius:10px;font-size:.65rem;font-weight:700;margin-right:5px;}
.effort-low{background:rgba(16,185,129,.12);color:#059669;}
.effort-med{background:rgba(245,158,11,.12);color:#b45309;}
.effort-high{background:rgba(239,68,68,.1);color:#dc2626;}
.conf-badge{display:inline-block;padding:2px 9px;border-radius:10px;font-size:.65rem;font-weight:700;}
.conf-high{background:rgba(99,88,255,.12);color:#6358ff;}
.conf-med{background:rgba(14,165,233,.12);color:#0284c7;}

.prompt-card{background:#fff;border:1.5px solid rgba(99,88,255,.1);border-radius:12px;padding:.8rem 1rem;text-align:center;}
.prompt-cat{font-family:'Syne',sans-serif;font-size:.65rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-bottom:4px;}
.prompt-pct{font-family:'Syne',sans-serif;font-size:1.6rem;font-weight:800;}
.prompt-label{font-size:.7rem;color:var(--muted);margin-top:2px;}

.src-chip {
  display:inline-flex; align-items:center;
  background:rgba(14,165,233,.08); border:1.5px solid rgba(14,165,233,.2);
  color:#0284c7; padding:3px 10px; border-radius:20px;
  font-size:.68rem; font-weight:600; margin:2px 3px 2px 0;
}
.src-chip-missing {
  display:inline-flex; align-items:center;
  background:rgba(239,68,68,.06); border:1.5px solid rgba(239,68,68,.2);
  color:#dc2626; padding:3px 10px; border-radius:20px;
  font-size:.68rem; font-weight:600; margin:2px 3px 2px 0;
}
.src-chip-competitor {
  display:inline-flex; align-items:center;
  background:rgba(245,158,11,.08); border:1.5px solid rgba(245,158,11,.25);
  color:#b45309; padding:3px 10px; border-radius:20px;
  font-size:.68rem; font-weight:600; margin:2px 3px 2px 0;
}

div.stButton>button {
  background:var(--grad1) !important; color:#fff !important;
  border:none !important; border-radius:10px !important;
  font-family:'Syne',sans-serif !important; font-weight:800 !important;
}
div[data-testid="stTabs"] [data-baseweb="tab"] {
  font-family:'Syne',sans-serif; font-weight:700; color:var(--text2) !important;
}
div[data-testid="stTabs"] [aria-selected="true"] {
  color:var(--purple) !important;
  border-bottom:3px solid var(--purple) !important;
}
div[data-testid="stSelectbox"]>div>div {
  background:#fff !important; border:1.5px solid rgba(99,88,255,.2) !important;
  border-radius:10px !important; color:var(--text) !important;
}
.stAlert{border-radius:12px !important;}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# DEMO DATA
# ─────────────────────────────────────────────────────────────────────────────
COMPETITORS = ["MakeMyTrip", "Goibibo", "Cleartrip", "EaseMyTrip", "Skyscanner", "Yatra", "Google Flights"]
BRANDS_ALL  = ["ixigo"] + COMPETITORS
ENGINES     = ["ChatGPT", "Gemini", "Perplexity", "Claude"]
ENGINE_COLORS = {"ChatGPT": "#10a37f", "Gemini": "#4285f4", "Perplexity": "#ff6b35", "Claude": "#cc785c"}

VISIBILITY = {
    "ixigo":          {"mention": 71, "recommended": 38, "cited": 29, "mentioned_not_rec": 33},
    "MakeMyTrip":     {"mention": 94, "recommended": 78, "cited": 61, "mentioned_not_rec": 16},
    "Goibibo":        {"mention": 82, "recommended": 54, "cited": 42, "mentioned_not_rec": 28},
    "Cleartrip":      {"mention": 65, "recommended": 34, "cited": 27, "mentioned_not_rec": 31},
    "EaseMyTrip":     {"mention": 58, "recommended": 28, "cited": 21, "mentioned_not_rec": 30},
    "Skyscanner":     {"mention": 74, "recommended": 52, "cited": 46, "mentioned_not_rec": 22},
    "Yatra":          {"mention": 43, "recommended": 18, "cited": 14, "mentioned_not_rec": 25},
    "Google Flights": {"mention": 88, "recommended": 71, "cited": 58, "mentioned_not_rec": 17},
}

SOV_RECOMMENDATION = {
    "MakeMyTrip": 27, "Google Flights": 22, "Goibibo": 16,
    "Skyscanner": 13, "ixigo": 10, "Cleartrip": 7, "EaseMyTrip": 5, "Yatra": 0,
}
SOV_CITATION = {
    "MakeMyTrip": 24, "Google Flights": 21, "Goibibo": 14,
    "Skyscanner": 15, "ixigo": 9, "Cleartrip": 8, "EaseMyTrip": 5, "Yatra": 4,
}

POSITION = {
    "ixigo":          {"1st": 12, "2nd": 19, "3rd": 23, "Lower": 46},
    "MakeMyTrip":     {"1st": 51, "2nd": 26, "3rd": 14, "Lower": 9},
    "Goibibo":        {"1st": 28, "2nd": 31, "3rd": 24, "Lower": 17},
    "Cleartrip":      {"1st": 14, "2nd": 22, "3rd": 28, "Lower": 36},
    "EaseMyTrip":     {"1st": 9,  "2nd": 18, "3rd": 22, "Lower": 51},
    "Skyscanner":     {"1st": 32, "2nd": 28, "3rd": 21, "Lower": 19},
    "Yatra":          {"1st": 5,  "2nd": 11, "3rd": 18, "Lower": 66},
    "Google Flights": {"1st": 44, "2nd": 27, "3rd": 16, "Lower": 13},
}
AVG_RANK = {
    "ixigo": 3.1, "MakeMyTrip": 1.6, "Google Flights": 1.8,
    "Goibibo": 2.2, "Skyscanner": 2.1, "Cleartrip": 2.9,
    "EaseMyTrip": 3.4, "Yatra": 4.2,
}

CITATION_DOMAINS = [
    {"domain": "makemytrip.com",     "freq": 74, "influence": 88, "type": "competitor"},
    {"domain": "google.com/flights", "freq": 67, "influence": 84, "type": "competitor"},
    {"domain": "skyscanner.net",     "freq": 58, "influence": 79, "type": "competitor"},
    {"domain": "goibibo.com",        "freq": 52, "influence": 71, "type": "competitor"},
    {"domain": "ixigo.com",          "freq": 41, "influence": 58, "type": "brand"},
    {"domain": "cleartrip.com",      "freq": 33, "influence": 44, "type": "competitor"},
    {"domain": "easemytrip.com",     "freq": 27, "influence": 36, "type": "competitor"},
    {"domain": "yatra.com",          "freq": 18, "influence": 22, "type": "competitor"},
    {"domain": "ndtvprofit.com",     "freq": 19, "influence": 28, "type": "news"},
    {"domain": "businesstoday.in",   "freq": 16, "influence": 24, "type": "news"},
    {"domain": "livemint.com",       "freq": 14, "influence": 21, "type": "news"},
    {"domain": "wikipedia.org",      "freq": 11, "influence": 19, "type": "reference"},
    {"domain": "holidify.com",       "freq": 8,  "influence": 11, "type": "travel-blog"},
    {"domain": "flightright.com",    "freq": 7,  "influence": 10, "type": "blog"},
    {"domain": "indiatvnews.com",    "freq": 9,  "influence": 12, "type": "news"},
]
MISSING_CITATIONS = [
    "ixigo blog — travel tips & route guides",
    "ixigo press / newsroom",
    "ixigo fare calendar pages",
    "ixigo train + flight combo pages",
    "ixigo travel insurance FAQ",
    "ixigo IRCTC partnership pages",
    "ixigo app review aggregator pages",
]
COMPETITOR_DOMAINS_OUTRANKING = [
    {"domain": "makemytrip.com", "gap": 33, "reason": "Deep content — city guides, airline reviews, customer stories"},
    {"domain": "google.com/flights", "gap": 26, "reason": "Google authority + real-time fare data embedded in answers"},
    {"domain": "skyscanner.net", "gap": 38, "reason": "Global authority, price comparison content in English"},
    {"domain": "goibibo.com", "gap": 13, "reason": "Strong hotel + flight bundle content indexed by LLMs"},
]

PROMPT_CATEGORIES = {
    "Brand": {
        "coverage": 68,
        "prompts": [
            {"q": "What is ixigo?",           "ixigo_visible": True,  "rec": False},
            {"q": "Is ixigo reliable?",        "ixigo_visible": True,  "rec": False},
            {"q": "ixigo app review",          "ixigo_visible": True,  "rec": True},
            {"q": "ixigo customer service",    "ixigo_visible": False, "rec": False},
            {"q": "ixigo refund policy",       "ixigo_visible": False, "rec": False},
        ]
    },
    "Commercial": {
        "coverage": 44,
        "prompts": [
            {"q": "Best flight booking app India",     "ixigo_visible": True,  "rec": False},
            {"q": "Cheapest flight booking site",      "ixigo_visible": True,  "rec": False},
            {"q": "Best app to book flights India",    "ixigo_visible": False, "rec": False},
            {"q": "Cheapest domestic flights India",   "ixigo_visible": True,  "rec": True},
            {"q": "Flight booking with EMI India",     "ixigo_visible": False, "rec": False},
        ]
    },
    "Transactional": {
        "coverage": 51,
        "prompts": [
            {"q": "Book Delhi to Mumbai flights",      "ixigo_visible": True,  "rec": False},
            {"q": "Cheapest Bangalore to Delhi flight","ixigo_visible": True,  "rec": True},
            {"q": "International flights from India",  "ixigo_visible": False, "rec": False},
            {"q": "Last minute flight deals India",    "ixigo_visible": True,  "rec": False},
            {"q": "Book flight with UPI",              "ixigo_visible": False, "rec": False},
        ]
    },
    "Trust": {
        "coverage": 29,
        "prompts": [
            {"q": "Is ixigo safe?",               "ixigo_visible": True,  "rec": False},
            {"q": "Is ixigo legit?",              "ixigo_visible": True,  "rec": False},
            {"q": "ixigo hidden charges?",        "ixigo_visible": False, "rec": False},
            {"q": "ixigo cancellation policy",    "ixigo_visible": False, "rec": False},
            {"q": "ixigo vs MakeMyTrip safety",   "ixigo_visible": False, "rec": False},
        ]
    },
    "Comparison": {
        "coverage": 38,
        "prompts": [
            {"q": "ixigo vs MakeMyTrip",              "ixigo_visible": True,  "rec": False},
            {"q": "ixigo vs Cleartrip",               "ixigo_visible": True,  "rec": False},
            {"q": "ixigo vs Goibibo",                 "ixigo_visible": False, "rec": False},
            {"q": "ixigo vs EaseMyTrip",              "ixigo_visible": False, "rec": False},
            {"q": "MakeMyTrip vs Goibibo vs ixigo",   "ixigo_visible": True,  "rec": False},
        ]
    },
    "Discovery": {
        "coverage": 22,
        "prompts": [
            {"q": "Best travel apps India",           "ixigo_visible": False, "rec": False},
            {"q": "Best flight booking apps 2024",    "ixigo_visible": True,  "rec": False},
            {"q": "Top travel platforms India",       "ixigo_visible": False, "rec": False},
            {"q": "Apps like MakeMyTrip",             "ixigo_visible": True,  "rec": False},
            {"q": "Train and flight booking app",     "ixigo_visible": True,  "rec": True},
        ]
    },
}

ACCURACY = {
    "Company facts (founding, HQ, listing)":    91,
    "Product features (filters, price alerts)": 76,
    "Routes & fares accuracy":                  58,
    "Discounts & offers described correctly":   44,
    "Partnerships (IRCTC, airline tie-ups)":    39,
}
HALLUCINATIONS = [
    {
        "type": "Incorrect Statement",
        "text": "ixigo described as primarily a hotel booking platform — not flights/trains",
        "freq": 14, "models": ["ChatGPT", "Gemini"], "source": "Outdated Wikipedia stub",
    },
    {
        "type": "Outdated Statement",
        "text": "ixigo train booking described as beta/limited — IRCTC integration not mentioned",
        "freq": 21, "models": ["Claude", "ChatGPT"], "source": "Old blog posts (2019–2021)",
    },
    {
        "type": "Missing Statement",
        "text": "ixigo price alert and fare calendar features omitted entirely from answers",
        "freq": 37, "models": ["ChatGPT", "Gemini", "Perplexity", "Claude"], "source": "No authoritative content indexed",
    },
    {
        "type": "Competitor Confusion",
        "text": "Goibibo hotel discounts attributed to ixigo in multiple instances",
        "freq": 5, "models": ["Gemini"], "source": "Travel aggregator listicles",
    },
    {
        "type": "Incorrect Statement",
        "text": "ixigo described as 'not available for international flights' — incorrect as of 2023",
        "freq": 18, "models": ["ChatGPT", "Claude", "Perplexity"], "source": "Old travel blog content",
    },
]

INSIGHTS = [
    {
        "title": "Close the Content Gap on Trust Queries",
        "text": "Trust prompts ('Is ixigo safe?', 'Is ixigo legit?') have only 29% coverage with 0 recommendations. A dedicated trust & security page covering SSL, RBI compliance, refund SLAs, and customer success stories can lift mention % by 18–22 points.",
        "lift": "+18–22% visibility", "effort": "Low", "confidence": "High",
    },
    {
        "title": "Fix Hallucination — International Flights Misconception",
        "text": "18% of prompts receive incorrect info that ixigo 'does not support international flights'. A schema-marked FAQ explicitly covering international routes, partner airlines, and fare comparison will directly correct this at the LLM training and RAG layer.",
        "lift": "+12% accuracy", "effort": "Low", "confidence": "High",
    },
    {
        "title": "Claim Missing Citation Sources",
        "text": "ixigo.com is cited only 41 times vs MakeMyTrip's 74. Publishing structured content (fare guides, route comparisons, airline reviews) and earning press coverage in BusinessToday, Livemint, NDTV will increase citation frequency by 25–35 points.",
        "lift": "+25–35 citation freq.", "effort": "Medium", "confidence": "High",
    },
    {
        "title": "Improve Position-1 Rate (12% → 35%+ target)",
        "text": "ixigo is recommended first in only 12% of prompts vs MakeMyTrip's 51%. Creating comparison pages ('ixigo vs MakeMyTrip fare comparison') and booking-intent content ('cheapest Delhi–Mumbai flights') will improve first-position rate significantly.",
        "lift": "+23 pp position-1 rate", "effort": "Medium", "confidence": "Medium",
    },
    {
        "title": "Update Wikipedia & Authoritative Reference Pages",
        "text": "Wikipedia's ixigo stub is outdated (last significant edit 2021), contributing to hallucinations about product features. Updating with current product capabilities, financial milestones, and IRCTC partnership will fix model knowledge gaps.",
        "lift": "Hallucination fix", "effort": "Low", "confidence": "High",
    },
    {
        "title": "Create FAQs for Discovery Queries",
        "text": "Discovery prompts ('Best travel apps India', 'Top travel platforms') have only 22% ixigo coverage. Structured 'Best Of' list-style pages where ixigo is listed first and linked will drive inclusion in aggregator lists that LLMs cite.",
        "lift": "+15–20% Discovery coverage", "effort": "Low", "confidence": "Medium",
    },
    {
        "title": "Publish Price Alert & Fare Calendar Content",
        "text": "37 hallucination instances involve missing feature descriptions — price alerts and fare calendar. These features are entirely absent from LLM knowledge bases because no indexed content exists. Feature-specific landing pages will fix this.",
        "lift": "Feature visibility +40%", "effort": "Low", "confidence": "High",
    },
    {
        "title": "Target Skyscanner's Citation Advantage",
        "text": "Skyscanner.net has 58 citation freq vs ixigo's 41, despite being a global non-India-first product. Creating India-specific flight search guides, airline rankings, and price comparison tools similar to Skyscanner's content format will reclaim India-flight category authority.",
        "lift": "+17 citation frequency", "effort": "High", "confidence": "Medium",
    },
]

COMPETITOR_WINS = [
    {
        "prompt": "Best flight booking app in India",
        "ixigo_pos": 4, "winner": "MakeMyTrip", "winner_pos": 1,
        "why": "MakeMyTrip has 200+ blog posts on this exact query. LLMs cite Livemint and Times of India reviews that consistently rank MMT first.",
        "source": "livemint.com, timesofindia.com, makemytrip.com/blog",
        "lift_if_fixed": "+11% recommendation rate",
    },
    {
        "prompt": "Best travel apps India 2024",
        "ixigo_pos": 0, "winner": "Google Flights", "winner_pos": 1,
        "why": "Google Flights gets implicit endorsement from Google's own signals. Most 'best apps' listicles don't include ixigo. ixigo lacks presence in English travel blog listicles.",
        "source": "holidify.com, indiatvnews.com, travel blogspot lists",
        "lift_if_fixed": "+8% Discovery coverage",
    },
    {
        "prompt": "Cheapest international flight app from India",
        "ixigo_pos": 0, "winner": "Skyscanner", "winner_pos": 1,
        "why": "Skyscanner has dominant global content on international fare comparison. ixigo has no dedicated international flight comparison pages indexed by LLMs.",
        "source": "skyscanner.net, flightright.com, quora threads",
        "lift_if_fixed": "+14% Transactional coverage",
    },
    {
        "prompt": "Is ixigo safe to book flights",
        "ixigo_pos": 2, "winner": "None (no recommendation)", "winner_pos": 0,
        "why": "All LLMs express uncertainty. No authoritative ixigo trust/safety page exists. Wikipedia does not cover trust credentials.",
        "source": "Reddit threads, Quora answers (negative sentiment bias)",
        "lift_if_fixed": "+22% Trust coverage",
    },
]

# ─────────────────────────────────────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────────────────────────────────────
def bar_html(label, val, max_val, color, suffix="", wide=False):
    pct = (val / max_val * 100) if max_val else 0
    lbl_cls = "bar-lbl-wide" if wide else "bar-lbl"
    return (
        f'<div class="bar-row">'
        f'<span class="{lbl_cls}" title="{label}">{label}</span>'
        f'<div class="bar-bg"><div class="bar-fill" style="width:{pct:.1f}%;background:{color};"></div></div>'
        f'<span class="bar-val">{val}{suffix}</span></div>'
    )

def pct_bar_html(label, pct, color, wide=False):
    lbl_cls = "bar-lbl-wide" if wide else "bar-lbl"
    return (
        f'<div class="bar-row">'
        f'<span class="{lbl_cls}" title="{label}">{label}</span>'
        f'<div class="bar-bg"><div class="bar-fill" style="width:{pct:.1f}%;background:{color};"></div></div>'
        f'<span class="bar-pct">{pct}%</span></div>'
    )

def kpi_card(num, label, delta=None, delta_dir="up", color="#6358ff"):
    delta_html = ""
    if delta:
        cls   = f"delta-{delta_dir}"
        arrow = "▲" if delta_dir == "up" else ("▼" if delta_dir == "down" else "—")
        delta_html = f'<div class="kpi-delta {cls}">{arrow} {delta}</div>'
    return (
        f'<div class="kpi-card">'
        f'<div class="kpi-num" style="background:linear-gradient(135deg,{color},{color}99);'
        f'-webkit-background-clip:text;-webkit-text-fill-color:transparent;">{num}</div>'
        f'<div class="kpi-label">{label}</div>'
        f'{delta_html}</div>'
    )

def coverage_pill(pct):
    if pct >= 60:
        return f'<span class="cov-pill cov-strong">✓ {pct}%</span>'
    elif pct >= 40:
        return f'<span class="cov-pill cov-moderate">~ {pct}%</span>'
    elif pct >= 15:
        return f'<span class="cov-pill cov-weak">↓ {pct}%</span>'
    else:
        return f'<span class="cov-pill cov-none">✗ {pct}%</span>'

def acc_bar_html(label, pct):
    if pct >= 75:
        color = "linear-gradient(90deg,#10b981,#34d399)"
        val_color = "#059669"
    elif pct >= 50:
        color = "linear-gradient(90deg,#f59e0b,#fbbf24)"
        val_color = "#b45309"
    else:
        color = "linear-gradient(90deg,#ef4444,#f87171)"
        val_color = "#dc2626"
    return (
        f'<div class="acc-row">'
        f'<span class="acc-lbl">{label}</span>'
        f'<div class="acc-bg"><div class="acc-fill" style="width:{pct}%;background:{color};"></div></div>'
        f'<span class="acc-val" style="color:{val_color};">{pct}%</span></div>'
    )

TH_STYLE = ("padding:.5rem .6rem;font-family:'Syne',sans-serif;font-size:.6rem;"
            "font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);"
            "border-bottom:1.5px solid var(--border);")

# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center;padding:.5rem 0 1.4rem;">
      <div style="font-size:2.2rem;margin-bottom:4px;">✈️</div>
      <div style="font-family:'Syne',sans-serif;font-weight:800;font-size:1.4rem;
        background:linear-gradient(90deg,#ff6b00,#ff9d00);-webkit-background-clip:text;
        -webkit-text-fill-color:transparent;">ixigo</div>
      <div style="color:rgba(255,157,0,.8);font-size:.68rem;margin-top:3px;font-weight:600;
        letter-spacing:.08em;text-transform:uppercase;">AEO Intelligence</div>
    </div>""", unsafe_allow_html=True)

    st.markdown('<div class="stl">Category</div>', unsafe_allow_html=True)
    st.selectbox("Category", ["Flight Booking & Air Travel"], label_visibility="collapsed")

    st.markdown('<div class="stl">Report Period</div>', unsafe_allow_html=True)
    period = st.selectbox("Period", ["June 2025 (Demo)", "May 2025", "April 2025"], label_visibility="collapsed")

    st.markdown('<div class="stl">AI Engines</div>', unsafe_allow_html=True)
    sel_engines = st.multiselect("Engines", ENGINES, default=ENGINES, label_visibility="collapsed")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div style="background:rgba(255,107,0,.12);border:1px solid rgba(255,107,0,.3);
      border-radius:12px;padding:.8rem 1rem;">
      <div style="font-family:'Syne',sans-serif;font-size:.62rem;font-weight:800;
        color:rgba(255,157,0,1);letter-spacing:.1em;text-transform:uppercase;margin-bottom:6px;">
        📊 Demo Mode
      </div>
      <div style="font-size:.72rem;color:rgba(255,255,255,.6);line-height:1.6;">
        Pre-generated AEO analysis for ixigo flight booking.<br><br>
        6 prompt categories · 8 brands · 4 AI engines · 90 prompts analysed.
      </div>
    </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# HERO
# ─────────────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="hero">
  <div class="hero-badge">✦ AEO Intelligence · Demo · {period}</div>
  <h1>ixigo — AI Visibility & Answer Engine Report</h1>
  <p>
    Flight Booking & Air Travel · India Market · Analysed across
    ChatGPT &nbsp;·&nbsp; Gemini &nbsp;·&nbsp; Perplexity &nbsp;·&nbsp; Claude
  </p>
  <div style="margin-top:.6rem;">
    <span class="hero-tag">🏷️ Brand Visibility</span>
    <span class="hero-tag">📊 Share of Voice</span>
    <span class="hero-tag">📍 Position Analysis</span>
    <span class="hero-tag">🔗 Citation Intelligence</span>
    <span class="hero-tag">🎯 Prompt Coverage</span>
    <span class="hero-tag">✅ Answer Accuracy</span>
    <span class="hero-tag">💡 Actionable Insights</span>
  </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# KPI STRIP
# ─────────────────────────────────────────────────────────────────────────────
kpi_cols = st.columns(5)
kpis = [
    ("71%",  "Prompt Visibility Rate",     "+4 pp MoM", "up",   "#6358ff"),
    ("38%",  "Recommendation Rate",        "-2 pp MoM", "down", "#ff6b00"),
    ("29%",  "Citation Rate",              "+1 pp MoM", "up",   "#0ea5e9"),
    ("10%",  "AI Share of Voice",          "Rank #5 of 8", "flat", "#f59e0b"),
    ("3.1",  "Avg Recommendation Rank",    "Target: <2.0", "down", "#ec4899"),
]
for col, (num, label, delta, ddir, color) in zip(kpi_cols, kpis):
    col.markdown(kpi_card(num, label, delta, ddir, color), unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# TABS
# ─────────────────────────────────────────────────────────────────────────────
tab_vis, tab_sov, tab_pos, tab_cite, tab_cov, tab_acc, tab_action = st.tabs([
    "🏆 Brand Visibility",
    "📊 Share of Voice",
    "📍 Position Analysis",
    "🔗 Citation Intelligence",
    "🎯 Prompt Coverage",
    "✅ Answer Accuracy",
    "💡 Actionable Insights",
])

# ═══════════════════════════════════════════════════════
# TAB 1 — BRAND VISIBILITY
# ═══════════════════════════════════════════════════════
with tab_vis:
    st.markdown('<div style="color:var(--muted);font-size:.82rem;margin-bottom:1rem;">'
                'For what % of prompts does each brand <b style="color:var(--text)">appear</b>, '
                'get <b style="color:var(--text)">recommended</b>, or get <b style="color:var(--text)">cited</b>?'
                ' · 90 prompts · 4 engines · Flight Booking category</div>', unsafe_allow_html=True)

    v1, v2 = st.columns(2)
    with v1:
        rows = "".join(
            pct_bar_html(b, VISIBILITY[b]["mention"],
                         "linear-gradient(90deg,#ff6b00,#ff9d00)" if b == "ixigo"
                         else "linear-gradient(90deg,#6358ff88,#6358ff)")
            for b in BRANDS_ALL
        )
        st.markdown(f'<div class="sec-card"><div class="sec-title">👁️ Brand Mention Rate (% of prompts)</div>{rows}</div>', unsafe_allow_html=True)

        rows2 = "".join(
            pct_bar_html(b, VISIBILITY[b]["mentioned_not_rec"],
                         "linear-gradient(90deg,#ff6b00aa,#ff6b00)" if b == "ixigo"
                         else "linear-gradient(90deg,#f59e0b88,#f59e0b)")
            for b in BRANDS_ALL
        )
        st.markdown(f'<div class="sec-card"><div class="sec-title">⚠️ Mentioned But NOT Recommended (%)</div>{rows2}</div>', unsafe_allow_html=True)

    with v2:
        rows3 = "".join(
            pct_bar_html(b, VISIBILITY[b]["recommended"],
                         "linear-gradient(90deg,#10b981aa,#10b981)" if b == "ixigo"
                         else "linear-gradient(90deg,#10b98188,#059669)")
            for b in BRANDS_ALL
        )
        st.markdown(f'<div class="sec-card"><div class="sec-title">⭐ Recommendation Rate (% of prompts)</div>{rows3}</div>', unsafe_allow_html=True)

        rows4 = "".join(
            pct_bar_html(b, VISIBILITY[b]["cited"],
                         "linear-gradient(90deg,#0ea5e9aa,#0ea5e9)" if b == "ixigo"
                         else "linear-gradient(90deg,#0ea5e988,#0284c7)")
            for b in BRANDS_ALL
        )
        st.markdown(f'<div class="sec-card"><div class="sec-title">🔗 Citation Rate (% of prompts)</div>{rows4}</div>', unsafe_allow_html=True)

    # Summary table
    rows_html = ""
    for b in BRANDS_ALL:
        v   = VISIBILITY[b]
        cls = "ixigo-row" if b == "ixigo" else ""
        name_style = 'font-weight:800;color:#ff6b00;' if b == "ixigo" else 'font-weight:500;'
        rows_html += (
            f'<tr class="{cls}">'
            f'<td style="{name_style}">{b}</td>'
            f'<td style="text-align:center;">{v["mention"]}%</td>'
            f'<td style="text-align:center;">{v["recommended"]}%</td>'
            f'<td style="text-align:center;">{v["cited"]}%</td>'
            f'<td style="text-align:center;">{v["mentioned_not_rec"]}%</td>'
            f'</tr>'
        )
    st.markdown(f"""
    <div class="sec-card">
      <div class="sec-title">📋 Full Visibility Summary</div>
      <table class="aeo-table">
        <thead><tr>
          <th style="{TH_STYLE}">Brand</th>
          <th style="{TH_STYLE}text-align:center;">Mention %</th>
          <th style="{TH_STYLE}text-align:center;">Recommended %</th>
          <th style="{TH_STYLE}text-align:center;">Cited %</th>
          <th style="{TH_STYLE}text-align:center;">Mentioned, Not Rec. %</th>
        </tr></thead>
        <tbody>{rows_html}</tbody>
      </table>
    </div>""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════
# TAB 2 — SHARE OF VOICE
# ═══════════════════════════════════════════════════════
with tab_sov:
    st.markdown('<div style="color:var(--muted);font-size:.82rem;margin-bottom:1rem;">'
                'AI Share of Voice — what % of all recommendations and citations does each brand capture?'
                '</div>', unsafe_allow_html=True)

    s1, s2 = st.columns(2)
    with s1:
        rows = "".join(
            pct_bar_html(b, pct,
                         "linear-gradient(90deg,#ff6b00,#ff9d00)" if b == "ixigo"
                         else "linear-gradient(90deg,#6358ff88,#6358ff)")
            for b, pct in sorted(SOV_RECOMMENDATION.items(), key=lambda x: -x[1])
        )
        ixigo_r = SOV_RECOMMENDATION["ixigo"]
        mmt_r   = SOV_RECOMMENDATION["MakeMyTrip"]
        st.markdown(
            f'<div class="sec-card"><div class="sec-title">⭐ Recommendation Share of Voice (%)</div>{rows}'
            f'<div style="margin-top:.8rem;padding:.6rem .8rem;background:rgba(255,107,0,.06);'
            f'border-radius:10px;border:1px solid rgba(255,107,0,.15);">'
            f'<span style="font-size:.76rem;color:var(--text2);">ixigo: <b style="color:#ff6b00;">{ixigo_r}%</b> · '
            f'Gap to leader (MMT): <b style="color:#dc2626;">−{mmt_r - ixigo_r} pp</b></span></div></div>',
            unsafe_allow_html=True
        )

    with s2:
        rows2 = "".join(
            pct_bar_html(b, pct,
                         "linear-gradient(90deg,#ff6b00,#ff9d00)" if b == "ixigo"
                         else "linear-gradient(90deg,#0ea5e988,#0ea5e9)")
            for b, pct in sorted(SOV_CITATION.items(), key=lambda x: -x[1])
        )
        ixigo_c = SOV_CITATION["ixigo"]
        mmt_c   = SOV_CITATION["MakeMyTrip"]
        st.markdown(
            f'<div class="sec-card"><div class="sec-title">🔗 Citation Share of Voice (%)</div>{rows2}'
            f'<div style="margin-top:.8rem;padding:.6rem .8rem;background:rgba(14,165,233,.06);'
            f'border-radius:10px;border:1px solid rgba(14,165,233,.15);">'
            f'<span style="font-size:.76rem;color:var(--text2);">ixigo: <b style="color:#0284c7;">{ixigo_c}%</b> · '
            f'Gap to leader (MMT): <b style="color:#dc2626;">−{mmt_c - ixigo_c} pp</b></span></div></div>',
            unsafe_allow_html=True
        )

    dom_items = [
        ("Recommendation Leaders", "🥇 MakeMyTrip (27%) · 🥈 Google Flights (22%) · 🥉 Goibibo (16%)", "#6358ff"),
        ("Citation Leaders",       "🥇 MakeMyTrip (24%) · 🥈 Google Flights (21%) · 🥉 Skyscanner (15%)", "#0ea5e9"),
    ]
    col_d1, col_d2 = st.columns(2)
    for col, (title, text, color) in zip([col_d1, col_d2], dom_items):
        col.markdown(f"""
        <div class="sec-card">
          <div class="sec-title">{title}</div>
          <div style="font-size:.88rem;color:var(--text2);line-height:1.8;">{text}</div>
        </div>""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════
# TAB 3 — POSITION ANALYSIS
# ═══════════════════════════════════════════════════════
with tab_pos:
    st.markdown('<div style="color:var(--muted);font-size:.82rem;margin-bottom:1rem;">'
                'When brands are recommended, at what position? Distribution by rank and average position.'
                '</div>', unsafe_allow_html=True)

    p1, p2 = st.columns([3, 2])
    with p1:
        rows_html = ""
        for b in BRANDS_ALL:
            pos = POSITION[b]
            name_style = 'font-weight:800;color:#ff6b00;' if b == "ixigo" else ''
            cls = "ixigo-row" if b == "ixigo" else ""
            rows_html += (
                f'<tr class="{cls}">'
                f'<td style="{name_style}">{b}</td>'
                f'<td style="text-align:center;"><span class="rank-badge rank-1">{pos["1st"]}</span></td>'
                f'<td style="text-align:center;"><span class="rank-badge rank-2">{pos["2nd"]}</span></td>'
                f'<td style="text-align:center;"><span class="rank-badge rank-3">{pos["3rd"]}</span></td>'
                f'<td style="text-align:center;"><span class="rank-badge rank-low">{pos["Lower"]}</span></td>'
                f'<td style="text-align:center;font-weight:700;">{AVG_RANK[b]}</td>'
                f'</tr>'
            )
        st.markdown(f"""
        <div class="sec-card">
          <div class="sec-title">📋 Position Distribution (recommendation count per rank)</div>
          <table class="aeo-table">
            <thead><tr>
              <th style="{TH_STYLE}">Brand</th>
              <th style="{TH_STYLE}text-align:center;">🥇 1st</th>
              <th style="{TH_STYLE}text-align:center;">🥈 2nd</th>
              <th style="{TH_STYLE}text-align:center;">🥉 3rd</th>
              <th style="{TH_STYLE}text-align:center;">Lower</th>
              <th style="{TH_STYLE}text-align:center;">Avg Rank</th>
            </tr></thead>
            <tbody>{rows_html}</tbody>
          </table>
        </div>""", unsafe_allow_html=True)

    with p2:
        ixigo_pos = POSITION["ixigo"]
        total_rec = sum(ixigo_pos.values())
        pos_rows = (
            bar_html("🥇 1st Position",  ixigo_pos["1st"],   total_rec, "linear-gradient(90deg,#f59e0b,#fbbf24)", " times") +
            bar_html("🥈 2nd Position",  ixigo_pos["2nd"],   total_rec, "linear-gradient(90deg,#94a3b8,#cbd5e1)", " times") +
            bar_html("🥉 3rd Position",  ixigo_pos["3rd"],   total_rec, "linear-gradient(90deg,#cd7c4b,#e8a87c)", " times") +
            bar_html("Lower Position",   ixigo_pos["Lower"], total_rec, "linear-gradient(90deg,#6358ff44,#6358ff88)", " times")
        )
        st.markdown(f"""
        <div class="sec-card">
          <div class="sec-title-orange">📍 ixigo Position Breakdown</div>
          <div style="text-align:center;margin-bottom:1rem;">
            <div style="font-family:'Syne',sans-serif;font-size:2.4rem;font-weight:800;
              background:var(--grad-ixigo);-webkit-background-clip:text;-webkit-text-fill-color:transparent;">
              {total_rec}</div>
            <div style="font-size:.7rem;color:var(--muted);font-weight:600;">Total Recommendations</div>
          </div>
          {pos_rows}
          <div style="margin-top:.8rem;padding:.6rem .8rem;background:rgba(255,107,0,.06);
            border-radius:10px;border:1px solid rgba(255,107,0,.15);">
            <div style="font-size:.74rem;color:var(--text2);line-height:1.5;">
              <b style="color:#ff6b00;">Avg rank: 3.1</b> · MakeMyTrip: 1.6 · Target: &lt;2.0
            </div>
          </div>
        </div>""", unsafe_allow_html=True)

        avg_rows = "".join(
            bar_html(b, rank, max(AVG_RANK.values()),
                     "linear-gradient(90deg,#ff6b00,#ff9d00)" if b == "ixigo"
                     else "linear-gradient(90deg,#6358ff88,#6358ff)")
            for b, rank in sorted(AVG_RANK.items(), key=lambda x: x[1])
        )
        st.markdown(f'<div class="sec-card"><div class="sec-title">📉 Avg Recommendation Rank (lower = better)</div>{avg_rows}</div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════
# TAB 4 — CITATION INTELLIGENCE
# ═══════════════════════════════════════════════════════
with tab_cite:
    st.markdown('<div style="color:var(--muted);font-size:.82rem;margin-bottom:1rem;">'
                'Which domains do LLMs cite when discussing flight booking & air travel? Source influence and gaps.'
                '</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        max_freq = max(d["freq"] for d in CITATION_DOMAINS)
        rows_cf = "".join(
            bar_html(d["domain"], d["freq"], max_freq,
                     "linear-gradient(90deg,#ff6b00,#ff9d00)" if d["type"] == "brand"
                     else "linear-gradient(90deg,#6358ff88,#6358ff)" if d["type"] == "competitor"
                     else "linear-gradient(90deg,#0ea5e988,#0ea5e9)" if d["type"] == "news"
                     else "linear-gradient(90deg,#94a3b888,#94a3b8)",
                     " cites", wide=True)
            for d in sorted(CITATION_DOMAINS, key=lambda x: -x["freq"])[:12]
        )
        st.markdown(
            f'<div class="sec-card"><div class="sec-title">🌐 Citation Frequency by Domain</div>{rows_cf}'
            f'<div style="margin-top:.5rem;font-size:.68rem;color:var(--muted);">🟠 ixigo · 🟣 Competitor · 🔵 News · ⚪ Other</div>'
            f'</div>',
            unsafe_allow_html=True
        )

    with c2:
        max_inf = max(d["influence"] for d in CITATION_DOMAINS)
        rows_inf = "".join(
            bar_html(d["domain"], d["influence"], max_inf,
                     "linear-gradient(90deg,#ff6b00,#ff9d00)" if d["type"] == "brand"
                     else "linear-gradient(90deg,#ec489988,#ec4899)" if d["type"] == "competitor"
                     else "linear-gradient(90deg,#10b98188,#10b981)" if d["type"] == "news"
                     else "linear-gradient(90deg,#94a3b888,#94a3b8)",
                     "/100", wide=True)
            for d in sorted(CITATION_DOMAINS, key=lambda x: -x["influence"])[:12]
        )
        st.markdown(
            f'<div class="sec-card"><div class="sec-title">⚡ Source Influence Score (/100)</div>{rows_inf}'
            f'<div style="margin-top:.5rem;font-size:.68rem;color:var(--muted);">How strongly a domain shapes LLM answers for this category</div>'
            f'</div>',
            unsafe_allow_html=True
        )

    # Competitor gaps
    st.markdown('<div class="sec-card"><div class="sec-title">⚔️ Competitor Domains Outperforming ixigo.com</div>', unsafe_allow_html=True)
    for comp in COMPETITOR_DOMAINS_OUTRANKING:
        st.markdown(f"""
        <div style="display:flex;align-items:center;gap:12px;margin-bottom:.6rem;padding:.7rem 1rem;
          background:rgba(239,68,68,.04);border:1px solid rgba(239,68,68,.12);border-radius:10px;">
          <div style="min-width:175px;"><span class="src-chip-competitor">⚔️ {comp["domain"]}</span></div>
          <div style="flex:1;font-size:.82rem;color:var(--text2);">{comp["reason"]}</div>
          <div style="min-width:80px;text-align:right;">
            <span style="font-family:'Syne',sans-serif;font-size:.8rem;font-weight:800;color:#dc2626;">+{comp["gap"]} gap</span>
          </div>
        </div>""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Missing citations + citation report
    col_m, col_r = st.columns(2)
    with col_m:
        chips = "".join(f'<span class="src-chip-missing">+ {m}</span>' for m in MISSING_CITATIONS)
        st.markdown(
            f'<div class="sec-card"><div class="sec-title">🚨 Missing Citations to Acquire</div>'
            f'<div>{chips}</div>'
            f'<div style="font-size:.73rem;color:var(--muted);margin-top:.6rem;">Creating these content assets enables LLMs to cite ixigo for the corresponding queries.</div>'
            f'</div>',
            unsafe_allow_html=True
        )

    with col_r:
        total_freq = sum(d["freq"] for d in CITATION_DOMAINS)
        rows_table = ""
        type_colors = {"brand":"#ff6b00","competitor":"#6358ff","news":"#0ea5e9","blog":"#10b981","reference":"#94a3b8","travel-blog":"#f59e0b"}
        for d in sorted(CITATION_DOMAINS, key=lambda x: -x["freq"])[:8]:
            share = round(d["freq"] / total_freq * 100, 1)
            tc = type_colors.get(d["type"], "#94a3b8")
            is_brand = d["type"] == "brand"
            rows_table += (
                f'<tr style="{"background:rgba(255,107,0,.03);" if is_brand else ""}">'
                f'<td style="{"font-weight:700;color:#ff6b00;" if is_brand else ""}">{d["domain"]}</td>'
                f'<td style="text-align:center;"><span style="background:{tc}22;color:{tc};padding:2px 7px;border-radius:7px;font-size:.63rem;font-weight:700;">{d["type"]}</span></td>'
                f'<td style="text-align:center;">{d["freq"]}</td>'
                f'<td style="text-align:center;">{share}%</td>'
                f'<td style="text-align:center;font-weight:700;">{d["influence"]}/100</td>'
                f'</tr>'
            )
        st.markdown(f"""
        <div class="sec-card">
          <div class="sec-title">📊 Citation Distribution Report</div>
          <table class="aeo-table">
            <thead><tr>
              <th style="{TH_STYLE}">Domain</th>
              <th style="{TH_STYLE}text-align:center;">Type</th>
              <th style="{TH_STYLE}text-align:center;">Freq.</th>
              <th style="{TH_STYLE}text-align:center;">Share</th>
              <th style="{TH_STYLE}text-align:center;">Influence</th>
            </tr></thead>
            <tbody>{rows_table}</tbody>
          </table>
        </div>""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════
# TAB 5 — PROMPT COVERAGE
# ═══════════════════════════════════════════════════════
with tab_cov:
    st.markdown('<div style="color:var(--muted);font-size:.82rem;margin-bottom:1rem;">'
                'How well does ixigo appear across different prompt intent categories? Coverage gaps and content-answer fit.'
                '</div>', unsafe_allow_html=True)

    CAT_COLORS = {
        "Brand": "#6358ff", "Commercial": "#ec4899",
        "Transactional": "#f59e0b", "Trust": "#ef4444",
        "Comparison": "#0ea5e9", "Discovery": "#10b981",
    }

    # Overview grid
    st.markdown('<div class="sec-card"><div class="sec-title">🗂️ Coverage by Prompt Category</div>', unsafe_allow_html=True)
    grid_cols = st.columns(6)
    for col, (cat, data) in zip(grid_cols, PROMPT_CATEGORIES.items()):
        pct = data["coverage"]
        color = CAT_COLORS[cat]
        status = "Strong" if pct >= 60 else ("Moderate" if pct >= 40 else ("Weak" if pct >= 15 else "Gap"))
        col.markdown(f"""
        <div class="prompt-card">
          <div class="prompt-cat">{cat}</div>
          <div class="prompt-pct" style="background:linear-gradient(135deg,{color},{color}88);
            -webkit-background-clip:text;-webkit-text-fill-color:transparent;">{pct}%</div>
          <div class="prompt-label">{status}</div>
        </div>""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Per-category breakdown
    cov_filter = st.selectbox("Filter by category", ["All"] + list(PROMPT_CATEGORIES.keys()), key="cov_filter")
    cats_to_show = PROMPT_CATEGORIES.items() if cov_filter == "All" else [(cov_filter, PROMPT_CATEGORIES[cov_filter])]

    for cat, data in cats_to_show:
        color   = CAT_COLORS.get(cat, "#6358ff")
        prompts = data["prompts"]
        vis_n   = sum(1 for p in prompts if p["ixigo_visible"])
        rec_n   = sum(1 for p in prompts if p["rec"])
        rows_p  = ""
        for p in prompts:
            vis_b = ('<span style="background:rgba(16,185,129,.12);color:#059669;padding:2px 9px;border-radius:8px;font-size:.65rem;font-weight:700;">✓ Visible</span>'
                     if p["ixigo_visible"] else
                     '<span style="background:rgba(239,68,68,.08);color:#dc2626;padding:2px 9px;border-radius:8px;font-size:.65rem;font-weight:700;">✗ Not Visible</span>')
            rec_b = ('<span style="background:rgba(99,88,255,.12);color:#6358ff;padding:2px 9px;border-radius:8px;font-size:.65rem;font-weight:700;">⭐ Rec</span>'
                     if p["rec"] else
                     '<span style="background:rgba(136,136,187,.08);color:var(--muted);padding:2px 9px;border-radius:8px;font-size:.65rem;font-weight:700;">— Not Rec</span>')
            rows_p += f'<tr><td style="font-size:.8rem;color:var(--text2);">{p["q"]}</td><td style="text-align:center;">{vis_b}</td><td style="text-align:center;">{rec_b}</td></tr>'

        st.markdown(f"""
        <div class="sec-card">
          <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:.8rem;">
            <div class="sec-title" style="margin-bottom:0;">{cat} Prompts</div>
            <div style="display:flex;gap:6px;align-items:center;">
              {coverage_pill(data["coverage"])}
              <span style="font-size:.72rem;color:var(--muted);">{vis_n}/{len(prompts)} visible · {rec_n} recommended</span>
            </div>
          </div>
          <table class="aeo-table">
            <thead><tr>
              <th style="{TH_STYLE}">Prompt</th>
              <th style="{TH_STYLE}text-align:center;">ixigo Visible</th>
              <th style="{TH_STYLE}text-align:center;">Recommended</th>
            </tr></thead>
            <tbody>{rows_p}</tbody>
          </table>
        </div>""", unsafe_allow_html=True)

    # Content-Answer Fit Scorecard
    scorecard = [
        ("Brand",        68, "Good definitions exist. Trust content missing.", "Moderate"),
        ("Commercial",   44, "Comparison pages need strengthening vs MMT/Goibibo.", "Weak"),
        ("Transactional",51, "Route pages exist but not optimally indexed.", "Moderate"),
        ("Trust",        29, "No dedicated safety/trust page. Major gap.", "Weak"),
        ("Comparison",   38, "Side-by-side comparison pages lack depth.", "Weak"),
        ("Discovery",    22, "Not present in travel app listicles. Largest gap.", "Gap"),
    ]
    fit_colors = {"Strong": "#059669", "Moderate": "#b45309", "Weak": "#dc2626", "Gap": "#94a3b8"}
    fit_bgs    = {"Strong": "rgba(16,185,129,.1)", "Moderate": "rgba(245,158,11,.1)", "Weak": "rgba(239,68,68,.08)", "Gap": "rgba(136,136,187,.08)"}
    rows_sc = ""
    for cat, score, note, fit in scorecard:
        color = CAT_COLORS.get(cat, "#6358ff")
        rows_sc += (
            f'<tr>'
            f'<td style="font-weight:600;">{cat}</td>'
            f'<td style="text-align:center;font-family:\'Syne\',sans-serif;font-weight:800;color:{color};">{score}%</td>'
            f'<td style="text-align:center;"><span style="background:{fit_bgs[fit]};color:{fit_colors[fit]};padding:2px 9px;border-radius:8px;font-size:.65rem;font-weight:700;">{fit}</span></td>'
            f'<td style="font-size:.78rem;color:var(--muted);">{note}</td>'
            f'</tr>'
        )
    st.markdown(f"""
    <div class="sec-card">
      <div class="sec-title">📐 Content-Answer Fit Scorecard</div>
      <table class="aeo-table">
        <thead><tr>
          <th style="{TH_STYLE}">Category</th>
          <th style="{TH_STYLE}text-align:center;">Coverage</th>
          <th style="{TH_STYLE}text-align:center;">Content Fit</th>
          <th style="{TH_STYLE}">Gap Summary</th>
        </tr></thead>
        <tbody>{rows_sc}</tbody>
      </table>
    </div>""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════
# TAB 6 — ANSWER ACCURACY
# ═══════════════════════════════════════════════════════
with tab_acc:
    st.markdown('<div style="color:var(--muted);font-size:.82rem;margin-bottom:1rem;">'
                'Brand accuracy when LLMs discuss ixigo — fact check, hallucination report, error attribution by engine.'
                '</div>', unsafe_allow_html=True)

    a1, a2 = st.columns([2, 3])
    with a1:
        acc_rows = "".join(acc_bar_html(label, pct) for label, pct in ACCURACY.items())
        st.markdown(
            f'<div class="sec-card"><div class="sec-title">✅ ixigo Fact Accuracy</div>{acc_rows}'
            f'<div style="margin-top:.8rem;padding:.6rem .8rem;background:rgba(245,158,11,.06);'
            f'border-radius:10px;border:1px solid rgba(245,158,11,.15);">'
            f'<span style="font-size:.76rem;color:var(--text2);">Overall: <b style="color:#b45309;">61% accurate</b> · '
            f'Key gap: Routes & fares (58%), Partnerships (39%)</span></div></div>',
            unsafe_allow_html=True
        )

        engine_acc = {"Claude": 74, "Perplexity": 68, "ChatGPT": 59, "Gemini": 53}
        eng_rows = "".join(acc_bar_html(e, a) for e, a in sorted(engine_acc.items(), key=lambda x: -x[1]))
        st.markdown(f'<div class="sec-card"><div class="sec-title">🤖 Accuracy by Engine</div>{eng_rows}</div>', unsafe_allow_html=True)

    with a2:
        hall_html = ""
        for h in HALLUCINATIONS:
            models_str = " · ".join(
                f'<span style="background:{ENGINE_COLORS.get(m,"#6358ff")}22;color:{ENGINE_COLORS.get(m,"#6358ff")};'
                f'padding:1px 7px;border-radius:6px;font-size:.63rem;font-weight:700;">{m}</span>'
                for m in h["models"]
            )
            hall_html += (
                f'<div class="hall-chip">'
                f'<div class="hall-type">⚠️ {h["type"]}</div>'
                f'<div class="hall-text">{h["text"]}</div>'
                f'<div class="hall-meta">Freq: <b>{h["freq"]} instances</b> &nbsp;·&nbsp; '
                f'Models: {models_str} &nbsp;·&nbsp; Source: <i>{h["source"]}</i></div>'
                f'</div>'
            )
        st.markdown(f'<div class="sec-card"><div class="sec-title">🚨 Hallucination Report</div>{hall_html}</div>', unsafe_allow_html=True)

    total_hall = sum(h["freq"] for h in HALLUCINATIONS)
    st.markdown(f"""
    <div class="sec-card">
      <div class="sec-title">📊 Hallucination Summary</div>
      <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px;">
        <div style="text-align:center;padding:.8rem;background:rgba(239,68,68,.06);border-radius:12px;border:1px solid rgba(239,68,68,.12);">
          <div style="font-family:'Syne',sans-serif;font-size:1.8rem;font-weight:800;color:#dc2626;">{total_hall}</div>
          <div style="font-size:.68rem;color:var(--muted);font-weight:600;">Total Errors Found</div>
        </div>
        <div style="text-align:center;padding:.8rem;background:rgba(239,68,68,.06);border-radius:12px;border:1px solid rgba(239,68,68,.12);">
          <div style="font-family:'Syne',sans-serif;font-size:1.8rem;font-weight:800;color:#dc2626;">{len(HALLUCINATIONS)}</div>
          <div style="font-size:.68rem;color:var(--muted);font-weight:600;">Error Categories</div>
        </div>
        <div style="text-align:center;padding:.8rem;background:rgba(245,158,11,.06);border-radius:12px;border:1px solid rgba(245,158,11,.12);">
          <div style="font-family:'Syne',sans-serif;font-size:1.8rem;font-weight:800;color:#b45309;">4</div>
          <div style="font-size:.68rem;color:var(--muted);font-weight:600;">Engines Affected</div>
        </div>
        <div style="text-align:center;padding:.8rem;background:rgba(16,185,129,.06);border-radius:12px;border:1px solid rgba(16,185,129,.12);">
          <div style="font-family:'Syne',sans-serif;font-size:1.8rem;font-weight:800;color:#059669;">61%</div>
          <div style="font-size:.68rem;color:var(--muted);font-weight:600;">Overall Accuracy</div>
        </div>
      </div>
    </div>""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════
# TAB 7 — ACTIONABLE INSIGHTS
# ═══════════════════════════════════════════════════════
with tab_action:
    st.markdown('<div style="color:var(--muted);font-size:.82rem;margin-bottom:1rem;">'
                'Exact prompts where competitors outrank ixigo · why models prefer them · visibility gain if gaps are closed.'
                '</div>', unsafe_allow_html=True)

    # Competitor gap deep-dive
    st.markdown('<div class="sec-card"><div class="sec-title">⚔️ Prompts Where Competitors Consistently Outrank ixigo</div>', unsafe_allow_html=True)
    for cw in COMPETITOR_WINS:
        pos_ixigo  = f"#{cw['ixigo_pos']}" if cw["ixigo_pos"] > 0 else "Not Shown"
        pos_winner = f"#{cw['winner_pos']}" if cw["winner_pos"] > 0 else "—"
        src_chips  = "".join(f'<span class="src-chip">🔗 {s.strip()}</span>' for s in cw["source"].split(","))
        st.markdown(f"""
        <div style="background:rgba(239,68,68,.03);border:1.5px solid rgba(239,68,68,.1);
          border-radius:14px;padding:1rem 1.2rem;margin-bottom:.7rem;">
          <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:.5rem;">
            <div style="font-family:'Syne',sans-serif;font-size:.84rem;font-weight:800;color:var(--text);">"{cw["prompt"]}"</div>
            <div style="display:flex;gap:8px;align-items:center;flex-shrink:0;margin-left:10px;">
              <span style="background:rgba(255,107,0,.12);color:#ff6b00;padding:2px 10px;border-radius:8px;font-size:.68rem;font-weight:800;">ixigo: {pos_ixigo}</span>
              <span style="background:rgba(99,88,255,.12);color:#6358ff;padding:2px 10px;border-radius:8px;font-size:.68rem;font-weight:800;">{cw["winner"]}: {pos_winner}</span>
            </div>
          </div>
          <div style="font-size:.8rem;color:var(--text2);margin-bottom:.5rem;line-height:1.55;">
            <b style="color:var(--text);">Why models prefer {cw["winner"]}:</b> {cw["why"]}
          </div>
          <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
            <span style="font-size:.68rem;color:var(--muted);">Sources:</span>
            {src_chips}
            <span style="background:rgba(16,185,129,.12);color:#059669;padding:2px 10px;border-radius:8px;
              font-size:.68rem;font-weight:700;margin-left:auto;">🎯 {cw["lift_if_fixed"]}</span>
          </div>
        </div>""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Recommended initiatives
    st.markdown('<div style="font-family:\'Syne\',sans-serif;font-size:.75rem;font-weight:800;'
                'letter-spacing:.1em;text-transform:uppercase;background:var(--grad1);'
                '-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:.8rem;">'
                '💡 Recommended Initiatives (sorted by Priority)</div>', unsafe_allow_html=True)

    effort_cls = {"Low": "effort-low", "Medium": "effort-med", "High": "effort-high"}
    conf_cls   = {"High": "conf-high", "Medium": "conf-med"}

    for i, ins in enumerate(INSIGHTS, 1):
        is_low    = ins["effort"] == "Low"
        card_cls  = "insight-card-orange" if is_low else "insight-card"
        title_cls = "insight-title-orange" if is_low else "insight-title"
        st.markdown(f"""
        <div class="{card_cls}">
          <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:4px;">
            <div class="{title_cls}">#{i} — {ins["title"]}</div>
            <div style="display:flex;gap:5px;flex-shrink:0;margin-left:10px;">
              <span class="effort-badge {effort_cls.get(ins['effort'],'effort-med')}">Effort: {ins["effort"]}</span>
              <span class="conf-badge {conf_cls.get(ins['confidence'],'conf-med')}">Confidence: {ins["confidence"]}</span>
            </div>
          </div>
          <div class="insight-text">{ins["text"]}</div>
          <div style="margin-top:.5rem;">
            <span style="background:rgba(16,185,129,.12);color:#059669;padding:3px 10px;border-radius:10px;font-size:.7rem;font-weight:800;">
              🎯 {ins["lift"]}
            </span>
          </div>
        </div>""", unsafe_allow_html=True)

    # Summary table
    rows_i = "".join(
        f'<tr>'
        f'<td style="font-size:.78rem;font-weight:600;">{ins["title"]}</td>'
        f'<td style="text-align:center;"><span class="effort-badge {effort_cls.get(ins["effort"],"effort-med")}">{ins["effort"]}</span></td>'
        f'<td style="text-align:center;"><span class="conf-badge {conf_cls.get(ins["confidence"],"conf-med")}">{ins["confidence"]}</span></td>'
        f'<td style="text-align:right;font-size:.76rem;font-weight:700;color:#059669;">{ins["lift"]}</td>'
        f'</tr>'
        for ins in INSIGHTS
    )
    st.markdown(f"""
    <div class="sec-card">
      <div class="sec-title">📋 All Initiatives Summary</div>
      <table class="aeo-table">
        <thead><tr>
          <th style="{TH_STYLE}">Initiative</th>
          <th style="{TH_STYLE}text-align:center;">Effort</th>
          <th style="{TH_STYLE}text-align:center;">Confidence</th>
          <th style="{TH_STYLE}text-align:right;">Expected Lift</th>
        </tr></thead>
        <tbody>{rows_i}</tbody>
      </table>
    </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div style="text-align:center;margin-top:2rem;padding:1.2rem;
  background:rgba(99,88,255,.04);border-radius:14px;border:1px solid rgba(99,88,255,.1);">
  <span style="font-family:'Syne',sans-serif;font-size:.68rem;font-weight:700;
    color:var(--muted);letter-spacing:.08em;text-transform:uppercase;">
    AEO Intelligence · ixigo Flight Booking Demo · {datetime.now().strftime('%B %Y')}
    &nbsp;·&nbsp; Demo data for presentation purposes
  </span>
</div>
""", unsafe_allow_html=True)
