from __future__ import annotations

import argparse
import json
from statistics import mean
from typing import Any, Dict, List


def learn_threshold(decisions: List[Dict[str, Any]], default_threshold: int) -> int:
    close_scores = [int(d.get("score", 0)) for d in decisions if str(d.get("decision", "")).lower() == "close"]
    keep_scores = [int(d.get("score", 0)) for d in decisions if str(d.get("decision", "")).lower() == "keep"]
    if close_scores and keep_scores:
        learned = int(round((mean(close_scores) + mean(keep_scores)) / 2.0))
        return max(1, min(10, learned))
    if close_scores:
        return max(1, min(10, int(round(mean(close_scores)))))
    return default_threshold


def score_process(proc: Dict[str, Any], threshold_mb: int) -> int:
    score = 0
    rss = int(proc.get("rss_mb", 0))
    cpu = float(proc.get("cpu_pct", 0.0))
    if rss > threshold_mb:
        score += 3
    if cpu > 15.0:
        score += 2
    if str(proc.get("name", "")).lower().startswith(("chrome", "code", "python")):
        score += 1
    return score


def run(processes: List[Dict[str, Any]], decisions: List[Dict[str, Any]], threshold_mb: int, close_score: int) -> Dict[str, Any]:
    learned_close_score = learn_threshold(decisions, close_score)
    rows = []
    for p in processes:
        s = score_process(p, threshold_mb)
        rows.append({**p, "score": s, "candidate_close": s >= learned_close_score})
    rows.sort(key=lambda x: x["score"], reverse=True)
    return {
        "learned_close_score": learned_close_score,
        "threshold_mb": threshold_mb,
        "candidates": [r for r in rows if r["candidate_close"]],
        "all": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Derived adaptive process learning governor")
    parser.add_argument("--processes", required=True, help="JSON list")
    parser.add_argument("--decisions", default="[]", help="JSON list: [{score, decision}]")
    parser.add_argument("--threshold-mb", type=int, default=700)
    parser.add_argument("--close-score", type=int, default=4)
    args = parser.parse_args()

    out = run(
        processes=json.loads(args.processes),
        decisions=json.loads(args.decisions),
        threshold_mb=args.threshold_mb,
        close_score=args.close_score,
    )
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
