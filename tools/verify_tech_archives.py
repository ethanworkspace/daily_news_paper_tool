"""完整驗證所有日期的技術拆解與每日匯報是否嚴格對應 registry repo。"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

from core.paths import assets_dir, digest_path, tech_path  # noqa: E402
from core.tech_arch import SIMPLIFIED_ONLY, display_name, load_registry  # noqa: E402
from core.tech_refs import has_github_outside_refs  # noqa: E402
from tools.audit_final import _digest_tech_section  # noqa: E402
from tools.global_dedupe_repair import all_days  # noqa: E402
from datetime import datetime  # noqa: E402

LAYER_MARKERS = (
    "【1. 輸入與感知層】",
    "【2. 模型推理層】",
    "【3. 工具與代理協作層】",
    "【4. 記憶與資料層】",
    "【5. 輸出與監控層】",
)


def verify() -> dict:
    registry = load_registry()
    days = sorted(all_days())
    errors: list[dict] = []
    anchor_days: dict[str, str] = {}
    title_days: dict[str, str] = {}

    for day in days:
        meta = registry.get(day)
        if not meta:
            errors.append({"day": day, "error": "registry_missing"})
            continue
        target_date = datetime.strptime(day, "%Y-%m-%d").date()
        full_name = str(meta["full_name"])
        title = display_name(meta)
        if full_name in anchor_days:
            errors.append({
                "day": day, "error": "duplicate_anchor_repo",
                "repo": full_name, "first_day": anchor_days[full_name],
            })
        else:
            anchor_days[full_name] = day
        if title in title_days:
            errors.append({
                "day": day, "error": "duplicate_tech_title",
                "title": title, "first_day": title_days[title],
            })
        else:
            title_days[title] = day
        anchor_url = str(meta["html_url"]).rstrip("/")
        expected_refs = {anchor_url}
        expected_refs.update(
            str(u) for u in (meta.get("paper_urls") or [])
            if str(u).startswith(("https://arxiv.org/", "https://doi.org/"))
        )

        tech_file = tech_path(ROOT, target_date)
        if not tech_file.exists():
            errors.append({"day": day, "error": "tech_missing"})
        else:
            text = tech_file.read_text(encoding="utf-8")
            expected_title = f"# AI 技術架構深度拆解：{display_name(meta)}"
            if not text.startswith(expected_title):
                errors.append({"day": day, "error": "title_mismatch", "expected": expected_title})
            if full_name not in text:
                errors.append({"day": day, "error": "anchor_not_in_text", "repo": full_name})
            for heading in ("## 二、海事", "## 三、醫療", "## 四、其他"):
                start = text.find(heading)
                if start < 0:
                    errors.append({"day": day, "error": "application_section_missing", "heading": heading})
                    continue
                end = text.find("\n## ", start + 1)
                section_text = text[start:end if end > 0 else len(text)]
                if full_name not in section_text:
                    errors.append({
                        "day": day, "error": "application_anchor_missing",
                        "heading": heading, "repo": full_name,
                    })
            for marker in LAYER_MARKERS:
                if marker not in text:
                    errors.append({"day": day, "error": "layer_missing", "marker": marker})
            if has_github_outside_refs(text):
                errors.append({"day": day, "error": "github_outside_references"})
            ref_lines = {
                line[2:].strip().rstrip("/")
                for line in text.splitlines()
                if line.startswith("- http")
            }
            if ref_lines != expected_refs:
                errors.append({
                    "day": day, "error": "reference_mismatch",
                    "missing": sorted(expected_refs - ref_lines),
                    "extra": sorted(ref_lines - expected_refs),
                })
            simplified = sorted({c for c in text if c in SIMPLIFIED_ONLY})
            if simplified:
                errors.append({"day": day, "error": "simplified_chars", "chars": simplified})

        image = assets_dir(ROOT, target_date) / "04_architecture.png"
        if not image.exists() or image.stat().st_size <= 1000:
            errors.append({"day": day, "error": "image_missing_or_small"})

        digest = digest_path(ROOT, target_date)
        if not digest.exists():
            errors.append({"day": day, "error": "digest_missing"})
        else:
            tech_section = _digest_tech_section(digest.read_text(encoding="utf-8"))
            if full_name not in tech_section:
                errors.append({"day": day, "error": "digest_anchor_missing", "repo": full_name})

    return {
        "days": len(days),
        "registry_days": len(registry),
        "errors": errors,
        "error_count": len(errors),
    }


if __name__ == "__main__":
    result = verify()
    print(json.dumps({
        "days": result["days"],
        "registry_days": result["registry_days"],
        "errors": result["errors"][:30],
        "error_count": result["error_count"],
    }, ensure_ascii=False, indent=2))
