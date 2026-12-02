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
from core.tech_arch import display_name, load_registry  # noqa: E402
from core.tech_refs import has_github_outside_refs  # noqa: E402


def _digest_tech_section(text: str) -> str:
    lines = text.splitlines()
    starts = [i for i, line in enumerate(lines) if line.startswith("## AI 架構深度拆解")]
    if not starts:
        return ""
    start = starts[0]
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return "\n".join(lines[start:end])


def audit() -> dict:
    days = all_days()
    existing = load_existing()
    registry = load_registry()
    seen: dict[str, list[str]] = defaultdict(list)
    anchor_days: dict[str, str] = {}
    title_days: dict[str, str] = {}
    errors: list[dict] = []
    summary: list[dict] = []

    for day in days:
        entry = {"day": day}
        meta = registry.get(day)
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
            if not meta:
                errors.append({"day": day, "kind": "tech", "error": "registry_anchor_missing"})
            else:
                full_name = str(meta.get("full_name") or "")
                title = display_name(meta)
                if full_name in anchor_days:
                    errors.append({
                        "day": day, "kind": "tech", "error": "duplicate_anchor_repo",
                        "repo": full_name, "first_day": anchor_days[full_name],
                    })
                else:
                    anchor_days[full_name] = day
                if title in title_days:
                    errors.append({
                        "day": day, "kind": "tech", "error": "duplicate_title",
                        "title": title, "first_day": title_days[title],
                    })
                else:
                    title_days[title] = day
                anchor_url = str(meta.get("html_url") or "").rstrip("/")
                paper_urls = {
                    str(u).strip()
                    for u in (meta.get("paper_urls") or [])
                    if str(u).strip().startswith(("https://arxiv.org/", "https://doi.org/"))
                }
                expected_refs = {anchor_url, *paper_urls}
                ref_lines = [
                    line[2:].strip()
                    for line in section(tech_text, "參考來源").splitlines()
                    if line.startswith("- http")
                ]
                ref_urls = {u.rstrip("/") for u in ref_lines}
                entry["tech_repo_anchor"] = int(anchor_url in ref_urls)
                if anchor_url not in ref_urls:
                    errors.append({"day": day, "kind": "tech", "error": "no_repo_anchor", "url": anchor_url})
                invalid = sorted(ref_urls - expected_refs)
                missing = sorted(expected_refs - ref_urls)
                if invalid:
                    errors.append({
                        "day": day, "kind": "tech", "error": "invalid_references",
                        "urls": invalid[:5],
                    })
                if missing:
                    errors.append({
                        "day": day, "kind": "tech", "error": "missing_references",
                        "urls": missing[:5],
                    })
                if full_name not in tech_text:
                    errors.append({"day": day, "kind": "tech", "error": "anchor_not_in_text", "repo": full_name})
                expected_title = f"# AI 技術架構深度拆解：{display_name(meta)}"
                if not tech_text.startswith(expected_title):
                    errors.append({"day": day, "kind": "tech", "error": "title_mismatch", "expected": expected_title})
                for marker in ("【1. 輸入與感知層】", "【2. 模型推理層】", "【3. 工具與代理協作層】",
                               "【4. 記憶與資料層】", "【5. 輸出與監控層】"):
                    if marker not in tech_text:
                        errors.append({"day": day, "kind": "tech", "error": "missing_layer", "marker": marker})
            if "## 對應 GitHub Repo" in tech_text:
                errors.append({"day": day, "kind": "tech", "error": "standalone_repo_section"})
            if has_github_outside_refs(tech_text):
                errors.append({"day": day, "kind": "tech", "error": "github_outside_references"})
            images = [f / "assets" / "04_architecture.png" for f in folders]
            images = [p for p in images if p.exists() and p.stat().st_size > 1000]
            entry["image"] = bool(images)
            if not images:
                errors.append({"day": day, "kind": "image", "error": "missing_or_too_small"})

        digest_path = ROOT / "每日匯報" / f"{day}_每日匯報.md"
        entry["digest"] = digest_path.exists()
        if not entry["digest"]:
            errors.append({"day": day, "kind": "digest", "error": "missing"})
        elif meta:
            digest_text = digest_path.read_text(encoding="utf-8")
            digest_tech = _digest_tech_section(digest_text)
            if str(meta.get("full_name") or "") not in digest_tech:
                errors.append({
                    "day": day, "kind": "digest", "error": "tech_anchor_missing",
                    "repo": meta.get("full_name"),
                })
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
