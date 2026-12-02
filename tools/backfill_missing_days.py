"""補跑缺少海事 GitHub repo 候選的日期。

沿用 DailyPipeline 的新聞／論文／repo 收集、全域去重、海事硬配額與寫檔流程，
只額外擴充 GitHub 海事 repo 查詢，避免把低品質或重複專案塞進每日清單。
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

from collectors.repo_engine import RepoEngine  # noqa: E402
from config import REPO_QUERIES  # noqa: E402
from core.paths import day_dir  # noqa: E402
from core.security import redact_secrets  # noqa: E402
from pipeline import DailyPipeline  # noqa: E402

EXTRA_MARITIME_QUERIES = [
    {"query": "maritime object detection", "hint": "maritime", "min_stars": 20, "per_page": 30},
    {"query": "autonomous vessel", "hint": "maritime", "min_stars": 20, "per_page": 30},
    {"query": "ship detection SAR", "hint": "maritime", "min_stars": 20, "per_page": 30},
    {"query": "vessel trajectory prediction", "hint": "maritime", "min_stars": 20, "per_page": 30},
    {"query": "marine robotics AI", "hint": "maritime", "min_stars": 20, "per_page": 30},
    {"query": "ocean observation machine learning", "hint": "maritime", "min_stars": 20, "per_page": 30},
]


def clean_stale_items(day: str) -> None:
    """force 重跑前移除舊論文／repo 檔，避免標題不同造成檔案殘留。"""
    folder = day_dir(ROOT, date.fromisoformat(day))
    if not folder.exists():
        return
    for pattern in ("02_論文_*.md", "03_專案_*.md"):
        for path in folder.glob(pattern):
            path.unlink()


def backfill(days: list[str]) -> dict:
    results: dict[str, dict] = {}
    for day in days:
        clean_stale_items(day)
        repo_engine = RepoEngine(
            queries=[*REPO_QUERIES, *EXTRA_MARITIME_QUERIES],
            allow_stale=True,
        )
        pipeline = DailyPipeline(root=ROOT, repo_engine=repo_engine, allow_stale=True)
        try:
            report = pipeline.run(
                target=day,
                news_count=10,
                paper_count=5,
                repo_count=5,
                write=True,
                push=False,
                use_ai=False,
                force=True,
            )
            results[day] = {
                "status": report.get("status"),
                "quotas": report.get("quotas", {}),
                "warnings": report.get("warnings", []),
            }
            print(f"[backfill] {day}: {report.get('status')} warnings={len(report.get('warnings', []))}")
        except Exception as exc:  # noqa: BLE001
            message = redact_secrets(exc)
            results[day] = {"status": "error", "error": message}
            print(f"[backfill] {day}: FAILED {message}")
    return results


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("days", nargs="+", help="要補跑的日期，例如 2026-11-25")
    args = parser.parse_args()
    results = backfill(args.days)
    bad = [d for d, r in results.items() if r.get("status") != "ok"]
    if bad:
        raise SystemExit(f"failed days: {', '.join(bad)}")
    print(json.dumps({d: r["quotas"] for d, r in results.items()}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
