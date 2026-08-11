# -*- coding: utf-8 -*-
"""
Headless AEO run — mirrors ixigo_aeo_v2.run_analysis exactly, but without the
Streamlit UI and with thread parallelism so it finishes in a few minutes.
Writes a fully-shaped run into ixigo_aeo_data.json that the dashboard picks up
under "Saved runs".
"""
import os, sys, json, time, argparse
from datetime import datetime
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dotenv import load_dotenv
load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))

import ixigo_aeo_v2 as app


def process_cell(cat, q, eng):
    """Fetch one answer and run all four Haiku analysis passes on it."""
    ans = app.fetch_answer(eng, q)
    cell = {"cat": cat, "q": q, "eng": eng, "answer": ans,
            "brand_mentions": {}, "recommendations": {}, "sources": [], "accuracy": []}
    if ans and not ans.startswith("__ERROR__"):
        cell["brand_mentions"] = app.detect_brand_mentions(ans)
        cell["recommendations"] = app.analyze_rec_position(ans)
        cell["sources"] = app.extract_sources(ans, eng)
        cell["accuracy"] = app.check_accuracy(ans, q)
    return cell


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--engines", default="ChatGPT,Gemini,Perplexity,Claude")
    ap.add_argument("--label", default=None)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--dynamic", action="store_true",
                    help="Generate prompts dynamically from real Google Trends demand (Option B)")
    ap.add_argument("--mode", default="structured", choices=["structured", "organic"],
                    help="structured=balanced 6-category set; organic=all questions from keywords, no brand forced")
    args = ap.parse_args()

    engines = [e.strip() for e in args.engines.split(",") if e.strip()]
    label = args.label or f"Live run {datetime.now().strftime('%Y-%m-%d %H:%M')}"

    # Prompt set: fixed benchmark (default) or dynamically generated from Trends
    prompt_pairs = list(app.ALL_PROMPTS)
    trend_keywords = []
    if args.dynamic:
        import dynamic_prompts as dp
        competitors = [b for b in app.BRANDS if b != app.PRIMARY]
        print(f"[dynamic] mode={args.mode}: fetching trending keywords + generating questions...", flush=True)
        prompts_dict, trend_keywords = dp.build_dynamic_prompts(
            app.PRIMARY, competitors, app.INDUSTRY, app.CFG["seeds"],
            app.CFG["rel_tokens"], app.CFG["block_tokens"], mode=args.mode)
        prompt_pairs = [(cat, q) for cat, qs in prompts_dict.items() for q in qs]
        print(f"[dynamic] {len(trend_keywords)} keywords -> {len(prompt_pairs)} questions "
              f"across {len(prompts_dict)} categories", flush=True)

    tasks = [(cat, q, eng) for cat, q in prompt_pairs for eng in engines]
    total = len(tasks)
    print(f"[start] {total} cells ({len(prompt_pairs)} prompts x {len(engines)} engines), "
          f"{args.workers} workers", flush=True)

    run = {"run_id": datetime.now().isoformat(), "label": label,
           "engines_used": engines,
           "prompts_used": [[cat, q] for cat, q in prompt_pairs],
           "prompt_source": (f"dynamic · {args.mode} (Google Trends)" if args.dynamic else "fixed benchmark"),
           "trend_keywords": [k.get("keyword") for k in trend_keywords],
           "answers": {}, "brand_mentions": {}, "recommendations": {},
           "sources": {}, "accuracy": [], "content_fit": [], "battle_cards": []}
    abc = defaultdict(list)

    done = 0
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(process_cell, c, q, e): (c, q, e) for c, q, e in tasks}
        for fut in as_completed(futs):
            c, q, e = futs[fut]
            done += 1
            try:
                cell = fut.result()
            except Exception as ex_err:
                print(f"[{done}/{total}] EXC {e} x {q[:35]}: {ex_err}", flush=True)
                continue
            key = f"{e}||{q}"
            run["answers"][key] = cell["answer"]
            if cell["answer"] and not cell["answer"].startswith("__ERROR__"):
                abc[c].append(cell["answer"])
            for brand, cnt in cell["brand_mentions"].items():
                run["brand_mentions"][f"{e}||{q}||{brand}"] = cnt
            for brand, info in cell["recommendations"].items():
                run["recommendations"][f"{e}||{q}||{brand}"] = info
            if cell["sources"]:
                run["sources"][key] = cell["sources"]
            for item in cell["accuracy"]:
                run["accuracy"].append({**item, "engine": e, "question": q, "category": c})
            ok = "ok " if (cell["answer"] and not cell["answer"].startswith("__ERROR__")) else "ERR"
            print(f"[{done}/{total}] {ok} {e:11s} {q[:42]}", flush=True)

    print("[synth] content-answer fit ...", flush=True)
    run["content_fit"] = app.synth_content_fit(dict(abc))

    data = app.load_data()
    data["runs"].append(run)
    app.save_data(data)

    n_ok = len([v for v in run["answers"].values() if v and not v.startswith("__ERROR__")])
    print(f"[done] label='{label}'  answers_ok={n_ok}/{total}  "
          f"brand_mentions={len(run['brand_mentions'])}  recs={len(run['recommendations'])}  "
          f"source_keys={len(run['sources'])}  accuracy={len(run['accuracy'])}", flush=True)


if __name__ == "__main__":
    main()
