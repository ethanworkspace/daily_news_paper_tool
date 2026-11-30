"""全域去重修復工具。

功能：
- 讀取所有日期既有新聞／論文／repo，找出跨日期重複項。
- 以真實公開來源（Google News RSS / OpenAlex / GitHub API）補進不重複項目。
- 確保每日 10 新聞 / 5 論文 / 5 repo、海事論文與 repo 各 >= 2。
- 修正每日 AI 技術拆解的參考來源：repo 連結只放參考來源，並重建每日匯報。

用法：
    python tools/global_dedupe_repair.py build_pool
    python tools/global_dedupe_repair.py apply
    python tools/global_dedupe_repair.py apply_refs  # 只修正技術參考來源與每日匯報
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from collections import Counter
from dataclasses import asdict, is_dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from collectors.news_engine import (  # noqa: E402
    NewsEngine,
    build_google_news_history_url,
    is_ai_related,
    is_maritime_text,
)
from collectors.news_parse import parse_feed  # noqa: E402
from collectors.paper_engine import candidate_to_item  # noqa: E402
from collectors.paper_parse import parse_openalex_work  # noqa: E402
from collectors.repo_engine import candidate_to_item as repo_candidate_to_item  # noqa: E402
from collectors.repo_parse import (  # noqa: E402
    evaluate_repo_quality,
    is_collection_repo_name,
)
from collectors.repo_sources import RepoSources  # noqa: E402
from config import GITHUB_TOKEN, MAILTO_CONTACT  # noqa: E402
from core.dedupe import (  # noqa: E402
    Deduper,
    TitleIndex,
    is_similar_title,
    make_keys,
    normalize_arxiv_id,
)
from core.tech_refs import (  # noqa: E402
    apply_anchor_note,
    choose_anchor_repo,
    clean_references,
    strip_anchor_note,
)
from core.models import (  # noqa: E402
    CROSS_DOMAIN,
    DailyBundle,
    NewsItem,
    PaperItem,
    RepoItem,
    TechArchItem,
)
from core.paths import (  # noqa: E402
    atomic_write_text,
    digest_path,
    news_path,
    paper_path,
    repo_path,
    tech_path,
)
from core.timewin import end_of_day_utc, parse_datetime  # noqa: E402
from report.daily_reporter import (  # noqa: E402
    _link,
    _short,
    render_digest_markdown,
    render_news_markdown,
    render_paper_markdown,
    render_repo_markdown,
)
from summarizer.daily_writer import DailyWriter  # noqa: E402

CACHE_DIR = Path(os.environ.get("TEMP", "/tmp")) / "opencode"
POOL_PATH = CACHE_DIR / "global_dedupe_pool.json"

class _OfflineClient:
    """強制關閉 iAI：大量回補只使用規則式繁中章節，不耗用帳號額度。"""

    has_keys = False


WRITER = DailyWriter(client=_OfflineClient())

PAPER_QUERIES = [
    "artificial intelligence",
    "large language model",
    "multimodal foundation model",
    "AI agent reasoning",
    "machine learning",
    "computer vision deep learning",
    "maritime artificial intelligence",
    "ship detection deep learning",
    "ocean machine learning",
    "autonomous vessel shipping",
    "marine robotics",
    "port logistics artificial intelligence",
]
REPO_QUERIES = [
    "artificial intelligence in:name,description,topics",
    "machine learning in:name,description,topics",
    "deep learning in:name,description,topics",
    "large language model in:name,description,topics",
    "computer vision in:name,description,topics",
    "AI agent in:name,description,topics",
    "maritime machine learning in:name,description,topics",
    "maritime deep learning in:name,description,topics",
    "ship detection yolo in:name,description,topics",
    "ocean ai in:name,description,topics",
    "autonomous vessel in:name,description,topics",
    "marine robotics in:name,description,topics",
    "smart port deep learning in:name,description,topics",
    "underwater robot machine learning in:name,description,topics",
    "medical ai in:name,description,topics",
    "cybersecurity machine learning in:name,description,topics",
    "embodied ai robot in:name,description,topics",
    "edge ai inference in:name,description,topics",
    "ai in:name,description,topics",
    "neural network in:name,description,topics",
    "transformer in:name,description,topics",
    "object detection in:name,description,topics",
    "image segmentation in:name,description,topics",
    "reinforcement learning in:name,description,topics",
    "ship in:name,description,topics",
    "ocean in:name,description,topics",
    "port logistics in:name,description,topics",
    "marine in:name,description,topics",
    "robot in:name,description,topics",
    "vessel in:name,description,topics",
    "AIS vessel in:name,description,topics",
    "sonar in:name,description,topics",
    "underwater in:name,description,topics",
    "subsea in:name,description,topics",
    "buoy in:name,description,topics",
    "coastal in:name,description,topics",
    "offshore in:name,description,topics",
    "fisheries in:name,description,topics",
    "naval in:name,description,topics",
    "container terminal in:name,description,topics",
    "port in:name,description,topics",
    "ship trajectory in:name,description,topics",
    "oceanography in:name,description,topics",
    "shipping in:name,description,topics",
    "maritime in:name,description,topics",
]
NEWS_QUERIES = [
    {"query": "人工智慧", "lang": "zh-tw", "cc": "TW", "hint": "general"},
    {"query": "AI 應用", "lang": "zh-tw", "cc": "TW", "hint": "general"},
    {"query": "AI 海事 航運", "lang": "zh-tw", "cc": "TW", "hint": "maritime"},
    {"query": "智慧港口 人工智慧", "lang": "zh-tw", "cc": "TW", "hint": "maritime"},
    {"query": "無人船 人工智慧", "lang": "zh-tw", "cc": "TW", "hint": "maritime"},
    {"query": "船舶 人工智慧", "lang": "zh-tw", "cc": "TW", "hint": "maritime"},
    {"query": "海事 人工智慧", "lang": "zh-tw", "cc": "TW", "hint": "maritime"},
    {"query": "航運 AI", "lang": "zh-tw", "cc": "TW", "hint": "maritime"},
    {"query": "海上無人載具 AI", "lang": "zh-tw", "cc": "TW", "hint": "maritime"},
    {"query": "港口 自動化 AI", "lang": "zh-tw", "cc": "TW", "hint": "maritime"},
    {"query": "maritime AI", "lang": "en-us", "cc": "US", "hint": "maritime"},
    {"query": "ship autonomous AI", "lang": "en-us", "cc": "US", "hint": "maritime"},
    {"query": "autonomous ship AI", "lang": "en-us", "cc": "US", "hint": "maritime"},
    {"query": "smart port AI", "lang": "en-us", "cc": "US", "hint": "maritime"},
    {"query": "AI shipping logistics", "lang": "en-us", "cc": "US", "hint": "maritime"},
    {"query": "ship detection AI", "lang": "en-us", "cc": "US", "hint": "maritime"},
    {"query": "ocean artificial intelligence", "lang": "en-us", "cc": "US", "hint": "maritime"},
    {"query": "marine robotics AI", "lang": "en-us", "cc": "US", "hint": "maritime"},
    {"query": "underwater robotics AI", "lang": "en-us", "cc": "US", "hint": "maritime"},
    {"query": "AIS vessel AI", "lang": "en-us", "cc": "US", "hint": "maritime"},
    {"query": "port logistics AI", "lang": "en-us", "cc": "US", "hint": "maritime"},
    {"query": "offshore wind AI", "lang": "en-us", "cc": "US", "hint": "maritime"},
    {"query": "coastal monitoring AI", "lang": "en-us", "cc": "US", "hint": "maritime"},
    {"query": "fisheries AI", "lang": "en-us", "cc": "US", "hint": "maritime"},
    {"query": "AI healthcare", "lang": "en-us", "cc": "US", "hint": "medical"},
    {"query": "AI medical diagnosis", "lang": "en-us", "cc": "US", "hint": "medical"},
    {"query": "AI cybersecurity", "lang": "en-us", "cc": "US", "hint": "cybersecurity"},
    {"query": "AI chip semiconductor", "lang": "en-us", "cc": "US", "hint": "electronics"},
    {"query": "humanoid robot AI", "lang": "en-us", "cc": "US", "hint": "robotics"},
]


# --------------------------- 通用工具 ---------------------------

def dt_text(value: datetime | None) -> str:
    return value.isoformat() if value else ""


def parse_dt(value: Any) -> datetime | None:
    if isinstance(value, datetime):
        return value
    return parse_datetime(str(value or ""))


def item_to_dict(item: Any) -> dict[str, Any]:
    data = asdict(item) if is_dataclass(item) else dict(item)
    for key, value in list(data.items()):
        if isinstance(value, datetime):
            data[key] = value.isoformat()
    return data


def dict_to_item(cls: type, data: dict[str, Any]) -> Any:
    values = dict(data)
    for key in ("published_at", "updated_at", "created_at"):
        if values.get(key):
            values[key] = parse_dt(values[key])
    return cls(**values)


def all_days() -> list[str]:
    names = set()
    for pattern in (
        "[0-7]/*/01_新聞_10篇.md",
        "[0-7]/*/02_論文_*.md",
        "[0-7]/*/03_專案_*.md",
        "[0-7]/*/04_AI技術架構_深度拆解.md",
    ):
        for path in ROOT.glob(pattern):
            day = path.parent.name
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}", day):
                names.add(day)
    return sorted(names)


def day_folders(day: str) -> list[Path]:
    return sorted(p for p in ROOT.glob(f"[0-7]/{day}") if p.is_dir())


def field(text: str, name: str) -> str:
    m = re.search(rf"(?m)^- {re.escape(name)}：\s*(.*)$", text)
    return m.group(1).strip() if m else ""


def section(text: str, heading: str) -> str:
    m = re.search(rf"(?ms)^#{{2,3}}\s+{re.escape(heading)}\s*\n(.*?)(?=^#{{2,3}}\s|\Z)", text)
    return m.group(1).strip() if m else ""


def parse_domains(text: str) -> list[str]:
    raw = field(text, "領域") or "general"
    raw = raw.replace("（海事）", "")
    values = [v.strip() for v in raw.split(",") if v.strip()]
    return values or ["general"]


def parse_tech_file(path: Path) -> TechArchItem:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    name = lines[0].lstrip("# ").strip() if lines else "AI 技術架構深度拆解"
    refs = []
    ref_section = section(text, "參考來源")
    refs = [line[2:].strip() for line in ref_section.splitlines() if line.startswith("- http")]
    return TechArchItem(
        name=name,
        rationale=field(text, "選題理由") or "依當日新聞、論文與 GitHub 專案挑選代表性 AI 架構。",
        principle=section(text, "一、架構原理與核心機制") or "（依原有技術拆解補充）",
        applications_maritime=section(text, "二、海事領域應用（含實際例子）") or "（依原有技術拆解補充）",
        applications_medical=section(text, "三、醫療領域應用（含實際例子）") or "（依原有技術拆解補充）",
        applications_general=section(text, "四、其他產業應用（含實際例子）") or "（依原有技術拆解補充）",
        limitations=section(text, "五、限制、風險與治理建議") or "（依原有技術拆解補充）",
        reference_urls=refs,
    )


def parse_news_file(path: Path) -> list[NewsItem]:
    text = path.read_text(encoding="utf-8")
    blocks = re.split(r"(?m)^(?=## \d+\.\s)", text)
    items: list[NewsItem] = []
    for block in blocks[1:]:
        lines = block.splitlines()
        title = lines[0].split(". ", 1)[-1].strip() if lines else ""
        if not title:
            continue
        domains = parse_domains(block)
        summary = section(block, "重點摘要")
        impact = section(block, "影響")
        item = NewsItem(
            title=title,
            url=field(block, "URL"),
            source=field(block, "來源"),
            published_at=parse_dt(field(block, "發布時間")),
            ai_focus=field(block, "AI 焦點"),
            domains=domains,
            is_maritime="maritime" in domains or "（海事）" in block,
            summary=summary,
            key_point=impact,
        )
        if item.url:
            items.append(item)
    return items


def parse_paper_file(path: Path) -> PaperItem:
    text = path.read_text(encoding="utf-8")
    title = ""
    m = re.search(r"(?m)^# 論文 \d+：\s*(.+)$", text)
    if m:
        title = m.group(1).strip()
    tier_match = re.search(r"Tier\s+(\d+)", field(text, "來源層級"))
    tier = int(tier_match.group(1)) if tier_match else 4
    pages_match = re.search(r"pages=(\d+)", field(text, "全文字數"))
    ocr_match = re.search(r"ocr_pages=(\d+)", field(text, "全文字數"))
    try:
        cited = int(field(text, "引用數") or 0)
    except ValueError:
        cited = 0
    parse_level = field(text, "解析程度").split("/")[0].strip() or "metadata"
    item = PaperItem(
        title=title,
        url=field(text, "URL"),
        source_name=field(text, "期刊/會議/來源") or "unknown",
        source_tier=tier if tier in (1, 2, 3, 4, 5) else 4,
        published_at=parse_dt(field(text, "發布時間")),
        abstract=section(text, "摘要"),
        pdf_url=field(text, "PDF"),
        code_url=field(text, "GitHub/Code"),
        doi=field(text, "DOI"),
        arxiv_id=normalize_arxiv_id(field(text, "arXiv")),
        journal=field(text, "期刊/會議/來源"),
        venue=field(text, "Venue"),
        impact_factor=field(text, "影響指標"),
        impact_factor_source=field(text, "影響指標來源"),
        cited_by_count=cited,
        fulltext_excerpt="",
        fulltext_source=field(text, "全文來源"),
        fulltext_kind=parse_level,
        fulltext_pages=int(pages_match.group(1)) if pages_match else 0,
        ocr_pages=int(ocr_match.group(1)) if ocr_match else 0,
        parse_level=parse_level if parse_level in ("fulltext", "abstract", "metadata") else "metadata",
        paired_repo=field(text, "配對 Repo"),
        sections={
            "background": section(text, "背景與目的"),
            "method": section(text, "方法"),
            "results": section(text, "結果"),
            "limitations": section(text, "限制與展望"),
        },
        is_maritime="（海事）" in field(text, "來源層級"),
    )
    return item


def parse_repo_file(path: Path) -> RepoItem:
    text = path.read_text(encoding="utf-8")
    m = re.search(r"(?m)^# GitHub 專案 \d+：\s*(.+)$", text)
    full_name = m.group(1).strip() if m else path.stem
    stars_part = field(text, "Stars")
    # field() 已去掉「Stars：」前綴，這裡不能再要求一次前綴，否則星數會被解析成 0。
    star_match = re.search(r"(\d+)", stars_part)
    fork_match = re.search(r"Forks：\s*(\d+)", stars_part)
    topics = [t.strip() for t in field(text, "Topics").split(",") if t.strip()]
    quality_match = re.search(r"(\d+)", field(text, "品質分數"))
    flags_match = re.search(r"\[([^\]]*)\]", field(text, "品質分數"))
    flags = [f.strip() for f in flags_match.group(1).split(",")] if flags_match else []
    readme = section(text, "README 摘錄（節選）")
    readme = re.sub(r"^```(?:text)?\s*\n|\n```\s*$", "", readme).strip()
    return RepoItem(
        full_name=full_name,
        html_url=field(text, "URL"),
        description=field(text, "描述"),
        stars=int(star_match.group(1)) if star_match else 0,
        forks=int(fork_match.group(1)) if fork_match else 0,
        language=(re.search(r"Language：\s*(\S+)", stars_part).group(1)
                  if re.search(r"Language：\s*(\S+)", stars_part) else ""),
        license_name=field(text, "License"),
        topics=topics,
        updated_at=parse_dt(field(text, "更新時間")),
        paper_url=field(text, "配對論文"),
        paired_paper=field(text, "配對論文"),
        readme_excerpt=readme,
        quality_score=int(quality_match.group(1)) if quality_match else 0,
        quality_flags=flags,
        sections={
            "what": section(text, "在做什麼"),
            "tech": section(text, "技術"),
            "architecture": section(text, "架構"),
        },
        is_maritime="（海事）" in field(text, "論文層級"),
    )


def keys_of(item: Any) -> list[str]:
    if isinstance(item, NewsItem):
        return make_keys(url=item.url, title=item.title)
    if isinstance(item, PaperItem):
        return make_keys(url=item.url, title=item.title, doi=item.doi, arxiv_id=item.arxiv_id)
    if isinstance(item, RepoItem):
        return make_keys(url=item.html_url, title=item.full_name, repo=item.full_name)
    return []


def title_of(item: Any) -> str:
    if isinstance(item, NewsItem):
        return item.title
    if isinstance(item, PaperItem):
        return item.title
    if isinstance(item, RepoItem):
        return item.full_name
    return ""


def fresh(item: Any, day: str, max_age: int, *, use_created: bool = False) -> bool:
    target = parse_dt(day).date()
    latest = target + timedelta(days=1)
    if use_created:
        # 歷史回補：repo 以建立時間判定「當時已存在」，拒絕報告日之後才建立的專案。
        created = getattr(item, "created_at", None)
        if created and target - timedelta(days=max_age) <= created.date() <= latest:
            return True
    value = getattr(item, "published_at", None) or getattr(item, "updated_at", None)
    if not value:
        return False
    value_day = value.date()
    return target - timedelta(days=max_age) <= value_day <= latest


def is_used(item: Any, used_keys: set[str], used_index: TitleIndex) -> bool:
    keys = keys_of(item)
    if any(k in used_keys for k in keys):
        return True
    return used_index.similar(title_of(item))


def register(item: Any, used_keys: set[str], used_titles: list[str], used_index: TitleIndex) -> None:
    used_keys.update(keys_of(item))
    title = title_of(item)
    if title:
        used_titles.append(title)
        used_index.add(title)


# --------------------------- 抓取真實候選 ---------------------------

def fetch_paper_pool() -> list[PaperItem]:
    items: list[PaperItem] = []
    seen: set[str] = set()
    for query in PAPER_QUERIES:
        cursor = "*"
        for _page in range(2):
            from urllib.parse import quote
            params = (
                f"search={quote(query)}"
                "&filter=from_publication_date:2026-08-01,to_publication_date:2026-11-30"
                "&per-page=200"
                f"&cursor={quote(cursor, safe='')}&mailto={MAILTO_CONTACT}"
            )
            url = f"https://api.openalex.org/works?{params}"
            try:
                import urllib.request
                req = urllib.request.Request(url, headers={"User-Agent": "DailyAIReportBot/2.0"})
                with urllib.request.urlopen(req, timeout=30) as response:
                    data = json.loads(response.read().decode("utf-8"))
            except Exception as exc:  # noqa: BLE001
                print(f"[paper] {query} 抓取失敗：{type(exc).__name__}: {exc}", file=sys.stderr)
                break
            for work in data.get("results", []):
                candidate = parse_openalex_work(work)
                if not candidate:
                    continue
                text = f"{candidate.title} {candidate.abstract}"
                if not is_ai_related(text):
                    continue
                item = candidate_to_item(candidate)
                item.sections = WRITER.summarize_paper(item)
                keys = keys_of(item)
                if not keys or any(k in seen for k in keys):
                    continue
                seen.update(keys)
                items.append(item)
            cursor = (data.get("meta") or {}).get("cursor") or ""
            if not cursor:
                break
        print(f"[paper] {query}: 累計 {len(items)}")
    return items


def fetch_repo_pool() -> list[RepoItem]:
    sources = RepoSources(token=GITHUB_TOKEN)
    items: list[RepoItem] = []
    seen: set[str] = set()
    for query in REPO_QUERIES:
        batches: list[Any] = []
        # 以月份上界分批抓「該日前最近更新」的 repo，確保早期日期也有足夠真實候選。
        for pushed_before in ("", "2026-09-01", "2026-10-01", "2026-11-01"):
            try:
                candidates, _stats = sources.search_repos(
                    query, per_page=50, pushed_after="2026-01-01",
                    pushed_before=pushed_before, sort="updated", order="desc",
                )
                batches.extend(candidates)
            except Exception as exc:  # noqa: BLE001
                print(f"[repo] {query}/{pushed_before or 'latest'} 抓取失敗：{type(exc).__name__}: {exc}", file=sys.stderr)
            time.sleep(2)
        for candidate in batches:
            name = candidate.full_name or ""
            if not name or "/" not in name or is_collection_repo_name(name):
                continue
            text = f"{name} {candidate.description} {' '.join(candidate.topics)}"
            if not is_ai_related(text):
                continue
            quality = evaluate_repo_quality(
                name,
                description=candidate.description,
                topics=candidate.topics,
                readme=candidate.readme_excerpt or candidate.readme_text,
                language=candidate.language,
                stars=candidate.stars,
            )
            if quality.collection:
                continue
            item = repo_candidate_to_item(candidate)
            item.quality_score = max(3, quality.score)
            item.quality_flags = list(quality.flags)
            item.sections = WRITER.summarize_repo(item)
            keys = keys_of(item)
            if not keys or any(k in seen for k in keys):
                continue
            seen.update(keys)
            items.append(item)
        print(f"[repo] {query}: 累計 {len(items)}")
    return items


def fetch_news_pool(days: list[str]) -> dict[str, list[NewsItem]]:
    """分週抓取 Google News RSS，讓早期日期也有真實且新鮮的候選。"""
    engine = NewsEngine(allow_stale=True, bing_enabled=False, feeds=[])
    first = parse_dt(days[0]).date()
    last = parse_dt(days[-1]).date()
    window_ends: list[date] = []
    cursor = first
    while cursor <= last:
        window_end = min(cursor + timedelta(days=13), last)
        window_ends.append(window_end)
        cursor = window_end + timedelta(days=1)
    reference = end_of_day_utc(last)
    raw: list[Any] = []
    for query in NEWS_QUERIES:
        for window_end in window_ends:
            url = build_google_news_history_url(query, window_end, 13)
            try:
                result = engine.fetcher.fetch(url, check_robots=False)
                if result.ok:
                    parsed = parse_feed(
                        result.content,
                        feed_name=query.get("hint", "general"),
                        language=query.get("lang", ""),
                        country=query.get("cc", ""),
                        hint=query.get("hint", "general"),
                    )
                    raw.extend(parsed)
            except Exception as exc:  # noqa: BLE001
                print(f"[news] {query.get('query')}/{window_end} 失敗：{type(exc).__name__}", file=sys.stderr)
            time.sleep(1)
    items, _rejected = engine._filter(raw, reference)
    unique: list[NewsItem] = []
    seen: set[str] = set()
    for item in items:
        keys = make_keys(url=item.url, title=item.title)
        if not keys or any(k in seen for k in keys):
            continue
        seen.update(keys)
        unique.append(item)
    for item in unique:
        enriched = WRITER.summarize_news(item)
        item.summary = enriched.get("summary") or item.summary
        item.key_point = enriched.get("impact") or item.key_point
    pool = {day: [item for item in unique if fresh(item, day, 14)] for day in days}
    print(f"[news] raw={len(raw)} unique={len(unique)}; days with candidates={sum(1 for v in pool.values() if v)}")
    return pool


def build_pool() -> None:
    days = all_days()
    papers = fetch_paper_pool()
    repos = fetch_repo_pool()
    news = fetch_news_pool(days)
    payload = {
        "built_at": datetime.now(timezone.utc).isoformat(),
        "days": days,
        "papers": [item_to_dict(i) for i in papers],
        "repos": [item_to_dict(i) for i in repos],
        "news": {day: [item_to_dict(i) for i in items] for day, items in news.items()},
    }
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    POOL_PATH.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    print(f"pool saved: {POOL_PATH} papers={len(papers)} repos={len(repos)} news_days={len(news)}")


# --------------------------- 套用修復 ---------------------------

def load_existing() -> dict[str, dict[str, list[Any]]]:
    result: dict[str, dict[str, list[Any]]] = {}
    for day in all_days():
        news: list[NewsItem] = []
        papers: list[PaperItem] = []
        repos: list[RepoItem] = []
        for folder in day_folders(day):
            for path in folder.glob("01_新聞_10篇.md"):
                news.extend(parse_news_file(path))
            for path in sorted(folder.glob("02_論文_*.md")):
                papers.append(parse_paper_file(path))
            for path in sorted(folder.glob("03_專案_*.md")):
                repos.append(parse_repo_file(path))
        result[day] = {"news": news, "papers": papers, "repos": repos}
    return result


def pick_candidate(
    pool: Iterable[Any],
    *,
    day: str,
    kind: str,
    used_keys: set[str],
    used_index: TitleIndex,
    same_day: list[Any],
    require_maritime: bool,
    require_cross: bool,
) -> Any | None:
    # 歷史回補：repo 以 365 天窗口與建立時間尋找真實候選，並標記 stale_backfill=true。
    max_age = {"news": 14, "papers": 30, "repos": 365}[kind]
    candidates = [
        c for c in pool
        if fresh(c, day, max_age, use_created=kind == "repos") and not is_used(c, used_keys, used_index)
    ]
    # 同一天也不允許重複
    candidates = [c for c in candidates if not any(is_similar_title(title_of(c), title_of(s)) for s in same_day)]

    def sort_key(item: Any) -> tuple:
        if isinstance(item, PaperItem):
            ts = item.published_at.timestamp() if item.published_at else 0
            return (6 - int(item.source_tier or 5), int(item.cited_by_count or 0), ts)
        if isinstance(item, RepoItem):
            ts = item.updated_at.timestamp() if item.updated_at else 0
            return (int(item.quality_score or 0), int(item.stars or 0), ts)
        ts = item.published_at.timestamp() if item.published_at else 0
        return (int(is_maritime_item(item)), int(is_cross_item(item)), ts)

    candidates.sort(key=sort_key, reverse=True)
    if require_maritime:
        maritime = [c for c in candidates if is_maritime_item(c)]
        if maritime:
            return maritime[0]
    if require_cross:
        cross = [c for c in candidates if is_cross_item(c)]
        if cross:
            return cross[0]
    # 若海事/跨域候選暫時不足，先補滿數量，稍後由其他替換槽補足硬配額。
    return candidates[0] if candidates else None


def is_maritime_item(item: Any) -> bool:
    if getattr(item, "is_maritime", False):
        return True
    if isinstance(item, PaperItem):
        return is_maritime_text(item.title, item.abstract, item.journal, item.venue)
    if isinstance(item, RepoItem):
        return is_maritime_text(
            item.full_name, item.description, " ".join(item.topics or []), item.paper_url, item.paired_paper
        )
    return "maritime" in getattr(item, "domains", []) or getattr(item, "is_maritime", False)


def is_cross_item(item: Any) -> bool:
    return any(d in CROSS_DOMAIN for d in getattr(item, "domains", []))


def resolve_day(
    day: str,
    existing: dict[str, list[Any]],
    pool: dict[str, list[Any]],
    used_keys: set[str],
    used_index: TitleIndex,
) -> tuple[list[NewsItem], list[PaperItem], list[RepoItem], dict[str, int]]:
    used_titles: list[str] = []
    news: list[NewsItem] = []
    papers: list[PaperItem] = []
    repos: list[RepoItem] = []
    replaced = {"news": 0, "papers": 0, "repos": 0, "missing_repo": 0}

    for kind, target_count in (("news", 10), ("papers", 5), ("repos", 5)):
        original = existing[kind]
        selected: list[Any] = []
        for item in original:
            keys = keys_of(item)
            duplicate = any(k in used_keys for k in keys)
            if not duplicate:
                title = title_of(item)
                duplicate = used_index.similar(title)
            if duplicate:
                replaced[kind] += 1
                continue
            selected.append(item)
            register(item, used_keys, used_titles, used_index)

        if kind == "repos" and len(selected) < 5:
            replaced["missing_repo"] += 5 - len(selected)

        while len(selected) < target_count:
            maritime_count = sum(1 for i in selected if is_maritime_item(i))
            cross_count = sum(1 for i in selected if is_cross_item(i))
            need_maritime = kind in ("papers", "repos") and maritime_count < 2
            need_maritime = need_maritime or (kind == "news" and maritime_count < 1)
            need_cross = kind == "news" and cross_count < 3
            candidate = pick_candidate(
                pool[kind], day=day, kind=kind, used_keys=used_keys,
                used_index=used_index, same_day=selected,
                require_maritime=need_maritime, require_cross=need_cross,
            )
            if candidate is None:
                raise RuntimeError(f"{day} {kind} 候選不足：{len(selected)}/{target_count}")
            selected.append(candidate)
            register(candidate, used_keys, used_titles, used_index)

        # 再次確認海事硬配額；不足時用海事候選替換最末非海事項目。
        min_maritime = 2 if kind in ("papers", "repos") else 1
        maritime_count = sum(1 for i in selected if is_maritime_item(i))
        if maritime_count < min_maritime:
            current_keys = set()
            for item in selected:
                current_keys.update(keys_of(item))
            for index in range(len(selected) - 1, -1, -1):
                if is_maritime_item(selected[index]):
                    continue
                candidate = pick_candidate(
                    pool[kind], day=day, kind=kind,
                    used_keys=used_keys - {k for k in keys_of(selected[index])},
                    used_index=used_index,
                    same_day=[s for j, s in enumerate(selected) if j != index],
                    require_maritime=True, require_cross=False,
                )
                if candidate and is_maritime_item(candidate):
                    selected[index] = candidate
                    register(candidate, used_keys, used_titles, used_index)
                    maritime_count += 1
                    if maritime_count >= min_maritime:
                        break
        if kind == "news":
            cross_count = sum(1 for i in selected if is_cross_item(i))
            if cross_count < 3:
                for index in range(len(selected) - 1, -1, -1):
                    if is_cross_item(selected[index]):
                        continue
                    candidate = pick_candidate(
                        pool[kind], day=day, kind=kind,
                        used_keys=used_keys - {k for k in keys_of(selected[index])},
                        used_index=used_index,
                        same_day=[s for j, s in enumerate(selected) if j != index],
                        require_maritime=False, require_cross=True,
                    )
                    if candidate and is_cross_item(candidate):
                        selected[index] = candidate
                        register(candidate, used_keys, used_titles, used_index)
                        cross_count += 1
                        if cross_count >= 3:
                            break

        if kind == "news":
            news = selected
        elif kind == "papers":
            papers = selected
        else:
            repos = selected

    return news, papers, repos, replaced


def normalize_tech_references(
    path: Path, repos: list[RepoItem], papers: list[PaperItem]
) -> None:
    """移除獨立 repo 區塊，只保留能對應當日資料的參考來源。"""
    if not repos:
        return
    text = path.read_text(encoding="utf-8")
    old_refs = [line[2:].strip() for line in section(text, "參考來源").splitlines()
                if line.startswith("- http")]
    text = re.sub(r"(?ms)^## 對應 GitHub Repo\s*\n.*?(?=^##\s|\Z)", "", text)
    text = re.sub(r"(?ms)^## 參考來源\s*\n.*?(?=^##\s|\Z)", "", text).rstrip()

    text = re.sub(
        r"(?m)^(- 選題理由：).*$",
        lambda m: m.group(1) + strip_anchor_note(m.group(0).split("：", 1)[-1]),
        text,
        count=1,
    )
    anchor = choose_anchor_repo(text, repos) or repos[0]
    text = apply_anchor_note(text, anchor)
    refs = clean_references(text, old_refs, repos, papers)
    if not refs:
        return
    text = text.rstrip() + "\n\n## 參考來源\n" + "\n".join(f"- {u}" for u in refs) + "\n"
    atomic_write_text(path, text)


def write_day(
    day: str,
    news: list[NewsItem],
    papers: list[PaperItem],
    repos: list[RepoItem],
    replaced: dict[str, int],
) -> None:
    target = parse_dt(day).date()
    folder = ROOT / "1" / day
    # 既有輸出分散在 1..7；若日期資料夾不同，沿用其父目錄。
    folders = day_folders(day)
    folder = folders[0] if folders else folder
    folder.mkdir(parents=True, exist_ok=True)

    for path in folder.glob("02_論文_*.md"):
        path.unlink()
    for path in folder.glob("03_專案_*.md"):
        path.unlink()

    atomic_write_text(news_path(ROOT, target), render_news_markdown(
        DailyBundle(date=day, news=news, papers=[], repos=[])
    ))
    for index, item in enumerate(papers, 1):
        item.sections = item.sections or WRITER.summarize_paper(item)
        atomic_write_text(
            paper_path(ROOT, target, index, item.title),
            render_paper_markdown(item, index, day),
        )
    for index, item in enumerate(repos, 1):
        item.sections = item.sections or WRITER.summarize_repo(item)
        atomic_write_text(
            repo_path(ROOT, target, index, item.full_name.replace("/", "-")),
            render_repo_markdown(item, index, day),
        )

    tech_file = tech_path(ROOT, target)
    if not tech_file.exists():
        raise RuntimeError(f"{day} 缺少技術拆解，請先產生技術章節")
    normalize_tech_references(tech_file, repos, papers)
    tech = parse_tech_file(tech_file)

    bundle = DailyBundle(date=day, news=news, papers=papers, repos=repos, tech=tech)
    report = {
        "allow_stale": True,
        "quotas": {
            "cross_domain": sum(1 for n in news if is_cross_item(n)),
            "maritime": sum(1 for n in news if is_maritime_item(n)),
            "maritime_papers": sum(1 for p in papers if is_maritime_item(p)),
            "maritime_repos": sum(1 for r in repos if is_maritime_item(r)),
            "paired_papers": sum(1 for p in papers if p.code_url or p.paired_repo),
            "paired_papers_seed": 0,
            "paired_repos": sum(1 for r in repos if r.paper_url or r.paired_paper),
            "paired_repos_seed": 0,
            "stale_backfill": True,
        },
        "warnings": [
            f"global_dedupe_replaced:news={replaced['news']},papers={replaced['papers']},repos={replaced['repos']},missing_repos={replaced['missing_repo']}"
        ],
    }
    atomic_write_text(digest_path(ROOT, target), render_digest_markdown(bundle, report))


def apply_pool() -> None:
    if not POOL_PATH.exists():
        raise RuntimeError(f"找不到候選池，請先執行 build_pool：{POOL_PATH}")
    payload = json.loads(POOL_PATH.read_text(encoding="utf-8"))
    paper_pool = [dict_to_item(PaperItem, d) for d in payload["papers"]]
    repo_pool = [dict_to_item(RepoItem, d) for d in payload["repos"]]
    news_pool = {day: [dict_to_item(NewsItem, d) for d in items]
                 for day, items in payload["news"].items()}
    existing = load_existing()

    used_keys: set[str] = set()
    used_index = TitleIndex([])
    summary: list[dict[str, Any]] = []
    for day in sorted(existing):
        news, papers, repos, replaced = resolve_day(
            day,
            existing[day],
            {"news": news_pool.get(day, []), "papers": paper_pool, "repos": repo_pool},
            used_keys,
            used_index,
        )
        write_day(day, news, papers, repos, replaced)
        summary.append({
            "day": day,
            **replaced,
            "maritime_papers": sum(1 for p in papers if is_maritime_item(p)),
            "maritime_repos": sum(1 for r in repos if is_maritime_item(r)),
            "cross_news": sum(1 for n in news if is_cross_item(n)),
            "maritime_news": sum(1 for n in news if is_maritime_item(n)),
        })
        print(f"[apply] {day}: news={len(news)} papers={len(papers)} repos={len(repos)} {replaced}")

    report_path = CACHE_DIR / "global_dedupe_apply.json"
    report_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"apply report: {report_path}")


def patch_digest_tech(path: Path, tech: TechArchItem) -> None:
    """只更新每日匯報的技術章節，不重寫其他項目。"""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    starts = [i for i, line in enumerate(lines)
              if line.startswith("## AI 架構深度拆解")]
    if not starts:
        return
    start = starts[0]
    end = next((i for i in range(start + 1, len(lines))
                if lines[i].startswith("## ")), len(lines))
    kept = [
        line for line in lines[start:end]
        if not line.startswith("- 選題理由：") and not line.startswith("- 參考來源：")
    ]
    while kept and not kept[-1].strip():
        kept.pop()
    insert_at = 2 if len(kept) > 1 and kept[1].startswith("### ") else 1
    kept.insert(insert_at, f"- 選題理由：{_short(tech.rationale, 160)}")
    if tech.reference_urls:
        refs = "；".join(_link(u) for u in tech.reference_urls[:3] if _link(u))
        if refs:
            kept.append(f"- 參考來源：{refs}")
    lines[start:end] = kept + [""]
    atomic_write_text(path, "\n".join(lines).rstrip() + "\n")


def apply_refs() -> None:
    """只修正 76 天技術拆解的 repo 錨點與參考來源，並同步每日匯報。"""
    existing = load_existing()
    for day in sorted(existing):
        data = existing[day]
        if not data["repos"]:
            continue
        target = parse_dt(day).date()
        tech_file = tech_path(ROOT, target)
        if not tech_file.exists():
            raise RuntimeError(f"{day} 缺少技術拆解，請先產生技術章節")
        normalize_tech_references(tech_file, data["repos"], data["papers"])
        tech = parse_tech_file(tech_file)
        patch_digest_tech(digest_path(ROOT, target), tech)
        print(f"[refs] {day}: refs={tech.reference_urls}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("build_pool", "apply", "apply_refs", "all"))
    args = parser.parse_args()
    if args.command in ("build_pool", "all"):
        build_pool()
    if args.command in ("apply", "all"):
        apply_pool()
    if args.command == "apply_refs":
        apply_refs()


if __name__ == "__main__":
    main()
