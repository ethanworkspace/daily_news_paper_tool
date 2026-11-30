"""以真實高 star GitHub AI repo 重寫每日 AI 技術架構與每日匯報技術章節。

使用 tools/data/tech_anchor_registry.json 的 GitHub API metadata 與 README，
只改 04_AI技術架構_深度拆解.md 與每日匯報的技術區塊；不變動新聞、論文、repo 檔。
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from types import SimpleNamespace
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

from core.models import TechArchItem  # noqa: E402
from core.paths import atomic_write_text, assets_dir, digest_path, tech_path  # noqa: E402
from core.tech_arch import build_tech, load_registry  # noqa: E402
from report.daily_reporter import embed_tech_image, render_tech_markdown  # noqa: E402
from tools.global_dedupe_repair import all_days  # noqa: E402

CACHE_DIR = Path(os.environ.get("TEMP", "/tmp")) / "opencode"
REPORT_PATH = CACHE_DIR / "rewrite_tech_archives.json"


def _digest_tech_lines(tech: TechArchItem) -> list[str]:
    from report.daily_reporter import _link, _short

    lines = [
        "## AI 架構深度拆解（1）",
        f"### {tech.name}",
        f"- 選題理由：{_short(tech.rationale, 160)}",
        f"- 原理摘要：{_short(tech.principle, 220)}",
        f"- 海事應用：{_short(tech.applications_maritime, 140)}",
        f"- 醫療應用：{_short(tech.applications_medical, 140)}",
        f"- 其他應用：{_short(tech.applications_general, 120)}",
        f"- 限制風險：{_short(tech.limitations, 120)}",
    ]
    refs = [u for u in tech.reference_urls if _link(u)]
    if refs:
        lines.append("- 參考來源：" + "；".join(_link(u) for u in refs))
    lines.append("")
    return lines


def patch_digest(path: Path, tech: TechArchItem) -> bool:
    if not path.exists():
        return False
    lines = path.read_text(encoding="utf-8").splitlines()
    starts = [i for i, line in enumerate(lines) if line.startswith("## AI 架構深度拆解")]
    if not starts:
        return False
    start = starts[0]
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    lines[start:end] = _digest_tech_lines(tech)
    atomic_write_text(path, "\n".join(lines).rstrip() + "\n")
    return True


def rewrite(days: Iterable[str]) -> dict:
    registry = load_registry()
    selected = sorted(d for d in days if d in registry)
    if not selected:
        raise RuntimeError("沒有可重寫的日期；請先執行 tools/build_tech_anchor_registry.py build")

    report: dict[str, dict] = {}
    for day in selected:
        meta = registry[day]
        tech = TechArchItem(**build_tech(day, meta)).validate()
        target_date = datetime.strptime(day, "%Y-%m-%d").date()
        tech_file = tech_path(ROOT, target_date)
        md = render_tech_markdown(tech, SimpleNamespace(date=day))
        atomic_write_text(tech_file, md)
        image = assets_dir(ROOT, target_date) / "04_architecture.png"
        embedded = False
        if image.exists():
            embedded = embed_tech_image(ROOT, day, image)

        digest = digest_path(ROOT, target_date)
        patched = patch_digest(digest, tech)
        report[day] = {
            "repo": meta["full_name"],
            "stars": int(meta.get("stars") or 0),
            "title": tech.name,
            "refs": tech.reference_urls,
            "image_embedded": embedded,
            "digest_updated": patched,
        }
        print(f"[rewrite] {day}: {meta['full_name']} → {tech.name}")

    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"report: {REPORT_PATH} ({len(report)} days)")
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--days", help="逗號分隔日期；省略時重寫全部 76 天")
    args = parser.parse_args()
    days = [d.strip() for d in args.days.split(",") if d.strip()] if args.days else all_days()
    rewrite(days)


if __name__ == "__main__":
    main()
