"""歷史輸出索引：供每日管線排除跨日期重複的新聞／論文／repo。

只讀取已落檔的 Markdown 中可靠欄位（標題、URL、DOI、arXiv、repo 全名），
轉成 `core.dedupe.make_keys` 使用的正規化鍵，不會重新解讀正文語意。
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable

from core.dedupe import make_keys

_URL_RE = re.compile(r"https?://[^\s<>\"'）)\]]+")
_TITLE_RE = re.compile(r"(?m)^#{1,6}\s*(?:\d+[.、：]\s*)?(.+?)\s*$")
_IGNORED_TITLES = {
    "重點摘要", "影響", "背景與目的", "方法", "結果", "限制與展望",
    "在做什麼", "技術", "架構", "README 摘錄（節選）", "選題理由",
    "架構原理與核心機制", "海事領域應用（含實際例子）", "醫療領域應用（含實際例子）",
    "其他產業應用（含實際例子）", "限制、風險與治理建議", "參考來源",
    "對應 GitHub Repo", "品質分數", "摘要", "每日 AI 匯報",
}
_FIELD_RE = re.compile(r"(?m)^-\s*(DOI|arXiv|URL|配對 Repo|配對論文|GitHub/Code|PDF)：\s*(\S.*?)\s*$")
_REPO_HEADING_RE = re.compile(
    r"(?m)^#{1,6}\s*GitHub\s*專案\s*\d+\s*[：:]\s*([A-Za-z0-9_.\-]+/[A-Za-z0-9_.\-]+)"
)
_GITHUB_REPO_RE = re.compile(r"github\.com/([A-Za-z0-9_.\-]+/[A-Za-z0-9_.\-]+)", re.IGNORECASE)


def _iter_history_files(root: Path, exclude_day: str | None = None) -> Iterable[Path]:
    for path in sorted(root.glob("[0-7]/*/*.md")):
        day = path.parent.name
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day):
            continue
        if exclude_day and day == exclude_day:
            continue
        if not re.match(r"(?:01_新聞|02_論文|03_專案|04_AI技術)", path.name):
            continue
        yield path


def _titles_from(text: str) -> list[str]:
    values: list[str] = []
    for match in _TITLE_RE.finditer(text):
        value = match.group(1).strip()
        if not value or value.startswith("#") or value in _IGNORED_TITLES:
            continue
        if re.fullmatch(r"\d+", value):
            continue
        values.append(value)
    return values


def collect_history_index(
    root: Path | str, *, exclude_day: str | None = None
) -> tuple[set[str], list[str]]:
    """回傳 (歷史去重鍵集合, 歷史標題清單)。

    `exclude_day` 用於重跑單一日期時排除該日自身的舊檔，避免把要替換的項目
    誤當成「歷史」而找不到候選。若要禁止任何重複，傳入 None。
    """
    root = Path(root)
    keys: set[str] = set()
    titles: list[str] = []
    for path in _iter_history_files(root, exclude_day=exclude_day):
        text = path.read_text(encoding="utf-8", errors="replace")
        urls = [u.rstrip(".,;)") for u in _URL_RE.findall(text)]
        doi = ""
        arxiv = ""
        repo = ""
        for name, value in _FIELD_RE.findall(text):
            value = value.strip()
            if name == "DOI":
                doi = value.split()[0]
            elif name == "arXiv":
                arxiv = value.split()[0]
            elif name == "配對 Repo" and "/" in value:
                repo = value.split()[0]
        for url in urls:
            keys.update(make_keys(url=url, doi=doi, arxiv_id=arxiv))
        if doi:
            keys.update(make_keys(doi=doi))
        if arxiv:
            keys.update(make_keys(arxiv_id=arxiv))
        repos = {repo} if repo else set()
        repos.update(_REPO_HEADING_RE.findall(text))
        for url in urls:
            repos.update(_GITHUB_REPO_RE.findall(url))
        for full_name in repos:
            if full_name:
                keys.update(make_keys(repo=full_name.rstrip(".")))
        for title in _titles_from(text):
            keys.update(make_keys(title=title))
            titles.append(title)
    return keys, titles
