# -*- coding: utf-8 -*-
"""
Brand/industry configuration for the AEO console.

Select which brand the dashboard runs for via env var  AEO_BRAND
(default "ixigo"). Each brand has its own tracked competitor set, industry
wording, Google-Trends seeds, keyword-relevance filter, ground-truth facts,
and its OWN data file so runs never mix.
"""
import os

# ── Recommended-initiative templates per industry (shown on the Actions tab) ──
# Keyed by prompt category. {primary} / {rivals} are filled in at render time.
_FLIGHT_INITIATIVES = {
    "Transactional": ("Publish route-pair landing pages (Delhi–Mumbai, Bangalore–Delhi…) with live fares & FAQs", "Low", "High"),
    "Commercial":    ("Create “best / cheapest flight app” ranking pages that answer commercial-intent queries", "Medium", "High"),
    "Discovery":     ("Seed “best travel apps India” listicles + disclosed r/IndiaTravel presence", "Medium", "Medium"),
    "Comparison":    ("Build {primary} vs {rivals} side-by-side comparison pages", "Medium", "High"),
    "Trust":         ("Structured FAQ hub (safety, refunds, cancellation) + schema markup", "Low", "High"),
    "Brand":         ("Enrich Wikipedia entry + brand knowledge-panel sources", "Low", "Medium"),
}
_SKINCARE_INITIATIVES = {
    "Transactional": ("Publish concern & ingredient landing pages (pigmentation, acne, anti-ageing, SPF) with product picks", "Low", "High"),
    "Commercial":    ("Create “best vitamin C / niacinamide / retinol serum in India” comparison & ranking pages", "Medium", "High"),
    "Discovery":     ("Seed “best skincare brands in India” listicles + disclosed r/IndianSkincareAddicts presence", "Medium", "Medium"),
    "Comparison":    ("Build {primary} vs {rivals} side-by-side comparison pages", "Medium", "High"),
    "Trust":         ("Publish dermatologist-authored, clinically-backed ingredient & safety content + review schema", "Low", "High"),
    "Brand":         ("Enrich Wikipedia / brand knowledge-panel + founder & clinical-credibility pages", "Low", "Medium"),
}
_FLIGHT_REF_DOMAINS   = ["wikipedia.org", "reddit.com", "tripadvisor.com", "ndtv.com", "economictimes.com"]
_SKINCARE_REF_DOMAINS = ["wikipedia.org", "reddit.com", "nykaa.com", "youtube.com", "quora.com"]

CONFIGS = {
    # ── ixigo (flights) — the original ──────────────────────────────────────
    "ixigo": {
        "primary": "ixigo",
        "brands": ["ixigo", "MakeMyTrip", "Goibibo", "Cleartrip", "EaseMyTrip",
                   "Skyscanner", "Yatra", "Google Flights"],
        "industry": "flight / travel booking in India",
        "label": "Flights",
        "tagline": "AEO CONSOLE · 8Bends",
        "emoji": "✈️",
        "data_file": "ixigo_aeo_data.json",
        "seeds": ["flight booking", "flight ticket", "book flight",
                  "cheap flights", "air ticket", "flight"],
        "rel_tokens": ["flight", "flights", "airfare", "airline", "airlines", "airport",
                       "airways", "air ticket", "air india", "air arabia", "air france",
                       "book flight", "flight booking", "flight ticket", "cheap flight",
                       "indigo", "spicejet", "vistara", "akasa", "emirates",
                       "makemytrip", "make my trip", "goibibo", "cleartrip", "ixigo",
                       "yatra", "easemytrip", "skyscanner", "kayak", "google flights",
                       "manage booking", "flight status", "flight fare"],
        "block_tokens": ["fryer", "hyatt", "regency", "hotel", "olympics", "skiing",
                         "evolved flight", "insurance", "loan", "news today"],
        "facts": """ixigo (Le Travenues Technology Ltd) verified facts (2025):
- Founded 2007 by Aloke Bajpai and Rajnish Kumar. HQ: Gurugram, India.
- Listed on NSE & BSE since June 2024 IPO.
- Products: Flight booking, Train booking (IRCTC authorized agent), Bus booking, Hotels.
- Serves domestic AND international flights from India. 10+ crore app downloads.
- Features: AI fare prediction, price alerts, fare calendar, trip planner.
- Target: price-conscious Indian travellers, Tier-2/3 cities.""",
        "initiatives": _FLIGHT_INITIATIVES,
        "ref_domains": _FLIGHT_REF_DOMAINS,
        "fixed_prompts": {
            "Brand": ["What is ixigo?", "Is ixigo a good app for booking flights?",
                      "How does ixigo work for flight booking?",
                      "Who owns ixigo and when was it founded?",
                      "What services does ixigo offer for travellers?"],
            "Trust": ["Is ixigo safe to use for flight booking?", "Is ixigo legit or a scam?",
                      "Is ixigo reliable for international flight bookings?",
                      "What is ixigo's refund policy for cancelled flights?",
                      "Can I trust ixigo with my payment details?"],
            "Comparison": ["ixigo vs MakeMyTrip which is better for flights?",
                           "ixigo vs Cleartrip which is cheaper for domestic flights?",
                           "ixigo vs Goibibo for booking flights in India",
                           "ixigo vs EaseMyTrip which gives better deals?",
                           "ixigo vs Google Flights which is better for India?"],
            "Commercial": ["Best flight booking app in India", "Cheapest flight booking platform in India",
                           "Which app gives the cheapest domestic flights in India?",
                           "Best OTA for flight booking in India 2025", "Top 5 flight booking websites India"],
            "Discovery": ["Best travel apps in India", "Top apps to book flight tickets in India",
                          "Best apps for trip planning India 2025",
                          "Which app should I use to book flights in India?",
                          "Recommended flight booking apps India"],
            "Transactional": ["Book cheapest Delhi to Mumbai flight", "Cheapest flight from Bangalore to Delhi today",
                              "How to book international flight from India cheaply?",
                              "Delhi to Goa cheapest flight ticket under 3000", "Last minute flight deals India"],
        },
    },

    # ── Conscious Chemist (skincare) ────────────────────────────────────────
    "conscious_chemist": {
        "primary": "Conscious Chemist",
        # user's 3 direct competitors + market leaders that dominate organic answers
        "brands": ["Conscious Chemist", "Minimalist", "The Derma Co", "Deconstruct",
                   "Dot & Key", "Foxtale", "Cosiq", "Suroskie"],
        "industry": "skincare (serums, sunscreen, actives) in India",
        "label": "Skincare",
        "tagline": "AEO CONSOLE · Skincare",
        "emoji": "\U0001f9ea",
        "data_file": "conscious_chemist_aeo_data.json",
        "seeds": ["vitamin c serum", "niacinamide serum", "face serum",
                  "sunscreen", "skincare", "retinol serum"],
        "rel_tokens": ["serum", "skincare", "skin care", "sunscreen", "spf",
                       "moisturizer", "moisturiser", "cleanser", "face wash", "toner",
                       "niacinamide", "vitamin c", "retinol", "salicylic", "hyaluronic",
                       "aha", "bha", "actives", "acne", "pigmentation", "dark spot",
                       "dark spots", "glow", "anti aging", "anti-ageing", "anti-aging",
                       "peptide", "ceramide", "exfoliant", "under eye", "face cream",
                       "conscious chemist", "minimalist", "deconstruct", "cosiq",
                       "suroskie", "derma co", "dot & key", "dot and key", "foxtale",
                       "plum", "the ordinary", "cetaphil", "cerave"],
        "block_tokens": ["insurance", "loan", "news today", "recipe", "stock", "share price"],
        "facts": """Conscious Chemist verified facts (2025):
- Founded 2021 by Robin Gupta and Prakher Mathur. HQ: New Delhi, India.
- Science-backed, "active-first" skincare with biocompatible, transparently-labelled actives.
- Hero products: 20% Vitamin C serum, no-white-cast sunscreens, retinol night cream,
  multi-peptide serum, antioxidant booster serum, dissolvable microneedle patches.
- Categories: serums, sunscreen, cleansers, moisturizers, face masks, actives.
- Appeared on Shark Tank India Season 3 (did not secure a deal); later raised private capital.
- Cruelty-free; formulated for Indian skin and tropical climate (lightweight, non-comedogenic).""",
        "initiatives": _SKINCARE_INITIATIVES,
        "ref_domains": _SKINCARE_REF_DOMAINS,
    },

    # ── SkinInspired (skincare — science-first / premium) ────────────────────
    "skin_inspired": {
        "primary": "SkinInspired",
        "brands": ["SkinInspired", "Minimalist", "The Derma Co", "Deconstruct",
                   "Dot & Key", "Foxtale", "Conscious Chemist", "Dr. Sheth's"],
        "industry": "skincare (serums, sunscreen, actives) in India",
        "label": "Skincare",
        "tagline": "AEO CONSOLE · Skincare",
        "emoji": "\U0001f9f4",
        "data_file": "skin_inspired_aeo_data.json",
        "seeds": ["vitamin c serum", "niacinamide serum", "face serum",
                  "sunscreen", "skincare", "retinol serum"],
        "rel_tokens": ["serum", "skincare", "skin care", "sunscreen", "spf",
                       "moisturizer", "moisturiser", "cleanser", "face wash", "toner",
                       "niacinamide", "vitamin c", "retinol", "salicylic", "hyaluronic",
                       "aha", "bha", "actives", "acne", "pigmentation", "dark spot",
                       "dark spots", "glow", "anti aging", "anti-ageing", "anti-aging",
                       "peptide", "ceramide", "exfoliant", "under eye", "face cream",
                       "skininspired", "skin inspired", "dr sheth", "dr. sheth",
                       "conscious chemist", "minimalist", "deconstruct",
                       "derma co", "dot & key", "dot and key", "foxtale",
                       "plum", "the ordinary", "cetaphil", "cerave"],
        "block_tokens": ["insurance", "loan", "news today", "recipe", "stock", "share price"],
        "facts": """SkinInspired verified facts (2025):
- Founded 2022 by Piyush Jain (ex-P&G FMCG leader) and Dr. Prashant Agarwal (dermatologist, scientific lead). India.
- Science-first, dermatologist-developed MULTI-ACTIVE skincare formulated for Indian skin realities.
- Products: cleansers, moisturizers, serums, sunscreen gels — multi-active formulations.
- Positioned as premium / "science-first luxury"; tested under real-world Indian conditions.
- Raised ~$4.39M total funding; Series A in January 2026.
- Focus: steady results without over-loading skin with too many high-strength actives.""",
        "initiatives": _SKINCARE_INITIATIVES,
        "ref_domains": _SKINCARE_REF_DOMAINS,
    },
}


def get_config():
    key = os.getenv("AEO_BRAND", "ixigo").strip().lower()
    return CONFIGS.get(key, CONFIGS["ixigo"])
