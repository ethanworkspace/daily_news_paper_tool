"""最終稽核：數量、跨日期去重、海事配額、技術 repo 錨點、架構圖存在。"""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.global_dedupe_repair import (  # noqa: E402
    all_days,
    day_folders,
    is_maritime_item,
    keys_of,
    load_existing,
    parse_tech_file,
    section,
)
from core.tech_refs import has_github_outside_refs, paper_reference_urls  # noqa: E402


def audit() -> dict:
    days = all_days()
    existing = load_existing()
    seen: dict[str, list[str]] = defaultdict(list)
    errors: list[dict] = []
    summary: list[dict] = []

    for day in days:
        entry = {"day": day}
        data = existing[day]
        for kind, expected in (("news", 10), ("papers", 5), ("repos", 5)):
            items = data[kind]
            entry[kind] = len(items)
            if len(items) != expected:
                errors.append({"day": day, "kind": kind, "error": f"count={len(items)} expected={expected}"})
            for item in items:
                for key in keys_of(item):
                    seen[key].append(day)

        entry["maritime_news"] = sum(1 for i in data["news"] if is_maritime_item(i))
        entry["maritime_papers"] = sum(1 for i in data["papers"] if is_maritime_item(i))
        entry["maritime_repos"] = sum(1 for i in data["repos"] if is_maritime_item(i))
        for kind, minimum in (("news", 1), ("papers", 2), ("repos", 2)):
            if entry[f"maritime_{kind}"] < minimum:
                errors.append({
                    "day": day, "kind": kind,
                    "error": f"maritime={entry[f'maritime_{kind}']} expected>={minimum}",
                })

        folders = day_folders(day)
        tech_files = [p for f in folders for p in f.glob("04_AI技術架構_深度拆解.md")]
        entry["tech"] = len(tech_files)
        if not tech_files:
            errors.append({"day": day, "kind": "tech", "error": "missing"})
        else:
            tech_text = tech_files[0].read_text(encoding="utf-8")
            repo_urls = {r.html_url.rstrip("/") for r in data["repos"] if r.html_url}
            paper_urls: set[str] = set()
            for p in data["papers"]:
                paper_urls.update(paper_reference_urls(p))
            ref_lines = [
                line[2:].strip()
                for line in section(tech_text, "參考來源").splitlines()
                if line.startswith("- http")
            ]
            ref_urls = {u.rstrip("/") for u in ref_lines}
            anchors = sorted(ref_urls & repo_urls)
            entry["tech_repo_anchor"] = len(anchors)
            if not anchors:
                errors.append({"day": day, "kind": "tech", "error": "no_repo_anchor"})
            if "## 對應 GitHub Repo" in tech_text:
                errors.append({"day": day, "kind": "tech", "error": "standalone_repo_section"})
            if has_github_outside_refs(tech_text):
                errors.append({"day": day, "kind": "tech", "error": "github_outside_references"})
            invalid = sorted(ref_urls - repo_urls - paper_urls)
            if invalid:
                errors.append({
                    "day": day, "kind": "tech", "error": "invalid_references",
                    "urls": invalid[:5],
                })
            images = [f / "assets" / "04_architecture.png" for f in folders]
            images = [p for p in images if p.exists() and p.stat().st_size > 1000]
            entry["image"] = bool(images)
            if not images:
                errors.append({"day": day, "kind": "image", "error": "missing_or_too_small"})

        digest_path = ROOT / "每日匯報" / f"{day}_每日匯報.md"
        entry["digest"] = digest_path.exists()
        if not entry["digest"]:
            errors.append({"day": day, "kind": "digest", "error": "missing"})
        summary.append(entry)

    duplicates = {
        key: sorted(set(values))
        for key, values in seen.items()
        if len(set(values)) > 1
    }
    by_prefix: dict[str, int] = defaultdict(int)
    for key in duplicates:
        by_prefix[key.split(":", 1)[0]] += 1
    return {
        "days": len(days),
        "duplicates": duplicates,
        "duplicate_keys": len(duplicates),
        "duplicate_keys_by_type": dict(by_prefix),
        "unique_items_by_key": len(seen),
        "errors": errors,
        "summary": summary,
    }


if __name__ == "__main__":
    result = audit()
    print(json.dumps({
        "days": result["days"],
        "duplicate_keys": result["duplicate_keys"],
        "unique_items_by_key": result["unique_items_by_key"],
        "errors": result["errors"][:50],
        "error_count": len(result["errors"]),
    }, ensure_ascii=False, indent=2))
