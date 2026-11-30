"""以每日 registry 的真實 repo 為主軸，重產 04_architecture.png。

使用 iAI Pic-large；圖中所有文字標籤限制為英文，避免生圖器產生不可讀中文。
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

from core.paths import assets_dir  # noqa: E402
from core.security import redact_secrets  # noqa: E402
from core.tech_arch import classify, load_registry  # noqa: E402
from iai_client import IAIClient  # noqa: E402
from tools.global_dedupe_repair import all_days  # noqa: E402

CACHE_DIR = Path(os.environ.get("TEMP", "/tmp")) / "opencode"
BACKUP_DIR = CACHE_DIR / "tech_image_backups"
REPORT_PATH = CACHE_DIR / "regenerate_tech_images.json"

ENGLISH_KEYWORDS: dict[str, list[str]] = {
    "vision": ["IMAGE", "VIDEO", "SEGMENTATION", "DETECTION", "TRACKING", "OCR", "POSE"],
    "llm_serving": ["TOKENS", "KV CACHE", "PAGED ATTENTION", "BATCHING", "TTFT", "GPU"],
    "model_framework": ["TENSORS", "MODEL DEFINITION", "TRAINING", "CHECKPOINT", "ATTENTION"],
    "agent": ["PLANNER", "TOOLS", "MEMORY", "WORKFLOW", "TRACES", "APPROVAL"],
    "rag": ["DOCUMENTS", "CHUNKS", "EMBEDDINGS", "VECTOR INDEX", "RERANK", "CITATIONS"],
    "speech": ["AUDIO", "VAD", "SPECTROGRAM", "ASR", "TIMESTAMPS", "WER"],
    "robotics": ["SENSORS", "SIMULATION", "POLICY", "ACTIONS", "SAFETY STOP"],
    "edge": ["ON DEVICE", "QUANTIZATION", "CPU", "GPU", "LOCAL API", "CACHE"],
    "mlops": ["EXPERIMENTS", "METRICS", "REGISTRY", "EVALUATION", "ALERTS"],
    "general_ml": ["FEATURES", "PIPELINE", "ESTIMATOR", "CROSS VALIDATION"],
    "general": ["INPUT", "MODEL", "API", "OUTPUT", "MONITORING"],
}


def build_prompt(day: str, meta: dict) -> str:
    full_name = str(meta.get("full_name") or "")
    category = classify(meta)
    topics = [str(t) for t in (meta.get("topics") or [])[:8] if re.fullmatch(r"[A-Za-z0-9_.+\-]+", str(t))]
    keywords = list(dict.fromkeys([*ENGLISH_KEYWORDS.get(category, []), *[t.upper() for t in topics]]))
    keyword_text = ", ".join(keywords[:12])
    return (
        "Clean vector technical architecture infographic, white background, professional blue-gray style. "
        "ALL TEXT IN THE IMAGE MUST BE ENGLISH ONLY. Absolutely no Chinese characters or non-Latin text. "
        f"Repository anchor: {full_name}. "
        f"Repository-specific technology keywords: {keyword_text}. "
        "Title the diagram with the repository name only. "
        "Draw five clearly labeled horizontal layers connected by arrows: "
        "INPUT / PERCEPTION, MODEL / REASONING, TOOLS / AGENTS, MEMORY / DATA, OUTPUT / MONITORING. "
        f"Place short English keyword labels inside the matching layers, emphasizing {keyword_text}. "
        "Add a small ENGLISH-ONLY guardrail box at the right side labeled SAFETY AND HUMAN REVIEW. "
        "Use short English nouns, no sentences, no decorative text, no logos."
    )


def regenerate(days: Iterable[str]) -> dict:
    registry = load_registry()
    selected = sorted(d for d in days if d in registry)
    if not selected:
        raise RuntimeError("沒有可重產圖片的可註冊日期")

    client = IAIClient()
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    report: dict[str, dict] = {}

    for day in selected:
        meta = registry[day]
        prompt = build_prompt(day, meta)
        target_date = datetime.strptime(day, "%Y-%m-%d").date()
        out = assets_dir(ROOT, target_date) / "04_architecture.png"
        if out.exists():
            shutil.copy2(out, BACKUP_DIR / f"{day}.png")
        tmp = out.with_suffix(".png.tmp")
        try:
            items = client.image(prompt, size="1024x1024", n=1)
            if not isinstance(items, list) or not items or not isinstance(items[0], dict):
                raise RuntimeError("生圖回應格式異常")
            client.save_image(items[0], tmp, max_bytes=10 * 1024 * 1024)
            tmp.replace(out)
            report[day] = {
                "repo": meta["full_name"],
                "status": "ok",
                "bytes": out.stat().st_size,
                "prompt": prompt[:400],
            }
            print(f"[image] {day}: {meta['full_name']} ok ({out.stat().st_size} bytes)")
        except Exception as exc:  # noqa: BLE001
            tmp.unlink(missing_ok=True)
            message = redact_secrets(exc)
            report[day] = {
                "repo": meta["full_name"],
                "status": "error",
                "error": message,
                "prompt": prompt[:400],
            }
            print(f"[image] {day}: {meta['full_name']} FAILED: {message}")

    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    ok = sum(1 for r in report.values() if r["status"] == "ok")
    print(f"report: {REPORT_PATH} ok={ok}/{len(report)}")
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--days", help="逗號分隔日期；省略時重產全部 76 天")
    args = parser.parse_args()
    days = [d.strip() for d in args.days.split(",") if d.strip()] if args.days else all_days()
    regenerate(days)


if __name__ == "__main__":
    main()
