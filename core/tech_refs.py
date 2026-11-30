"""技術拆解的 repo 錨點與參考來源清理。

原則：
- 對應的 GitHub repo 只放進「參考來源」，不另開獨立區塊。
- 參考來源只保留當日論文，以及與技術內文最相關的當日 GitHub repo。
- 選題理由可用 repo 全名做為錨點說明，但不得在參考來源以外放 GitHub URL。
"""
from __future__ import annotations

import math
import re
from typing import Any, Iterable

ANCHOR_MARKER = "【實作錨點】"

_GITHUB_RE = re.compile(r"github\.com/", re.I)
_EN_RE = re.compile(r"[a-z][a-z0-9+#._-]{2,}")
_CJK_RE = re.compile(r"[\u3400-\u9fff]{2,}")
_NOISE_RE = re.compile(
    r"portfolio|github\.io|coursework|course|assignment|milestone|starter|"
    r"tutorial|awesome|blog|digest|newsletter|whatsapp|keyword rank|"
    r"spec-driven|harness|config|skillset|independent third-party profile|"
    r"public api surface|productivity|notes app|workspace|booking platform|"
    r"support desk|analytics|self-driving products|observability",
    re.I,
)
_STOP = {
    "the", "and", "for", "with", "from", "that", "this", "into", "using",
    "based", "model", "models", "data", "learning", "system", "systems",
    "架構", "模型", "系統", "資料", "技術", "方法", "應用", "分析", "平台",
}
_GENERIC_SLUGS = {
    "transformer", "transformers", "ocean", "robotics", "skills", "agent",
    "agents", "studio", "compass", "halo", "abstract", "template", "demo",
    "project", "portfolio", "website", "app", "tool", "tools",
}
# 中文架構詞 → 英文 repo 描述常見用語，避免只靠中英同形詞配對。
_CONCEPTS: dict[str, tuple[str, ...]] = {
    "推理": ("reasoning", "inference"),
    "推論": ("inference", "reasoning"),
    "強化": ("reinforcement", "rl"),
    "記憶": ("memory", "cache", "state"),
    "注意力": ("attention",),
    "檢索": ("retrieval", "rag", "search"),
    "視覺": ("vision", "visual", "image", "cv"),
    "影像": ("image", "vision"),
    "語言": ("language", "llm", "nlp"),
    "代理": ("agent", "agentic", "orchestration", "workflow"),
    "多模態": ("multimodal", "multi-modal"),
    "分割": ("segmentation", "segment"),
    "擴散": ("diffusion",),
    "語音": ("speech", "audio", "voice", "asr", "tts"),
    "影片": ("video",),
    "機器人": ("robot", "robotics", "embodied"),
    "圖神經": ("graph", "gnn"),
    "知識圖譜": ("knowledge graph", "kg"),
    "數位雙生": ("digital twin", "simulation"),
    "優化": ("optimization", "optimiser", "optimizer"),
    "編譯": ("compiler", "compiled", "tensorrt"),
    "端側": ("edge", "on-device", "local"),
    "服務": ("serving", "server", "deployment"),
    "量化": ("quantization", "quantized", "gguf"),
    "軌跡": ("trajectory", "forecasting"),
    "氣象": ("weather", "forecast", "climate"),
    "海事": ("maritime", "ship", "vessel", "ocean", "marine"),
    "對齊": ("alignment", "contrastive"),
}


def clean_url(value: object) -> str:
    return str(value or "").strip().rstrip("/")


def normalize_text(value: object) -> str:
    return "".join(ch for ch in str(value or "").casefold() if ch.isalnum())


def tech_text(data: Any) -> str:
    """從 dict 或 TechArchItem 取得可用於比對的完整文字。"""
    keys = (
        "name", "rationale", "principle", "applications_maritime",
        "applications_medical", "applications_general", "limitations",
    )
    if isinstance(data, dict):
        parts = [data.get(key) for key in keys]
    else:
        parts = [getattr(data, key, "") for key in keys]
    return "\n".join(str(part or "") for part in parts)


def _tokens(text: object) -> set[str]:
    raw = str(text or "").casefold()
    tokens = {m.group(0) for m in _EN_RE.finditer(raw)}
    for run in _CJK_RE.findall(raw):
        for size in (2, 3):
            for i in range(len(run) - size + 1):
                tokens.add(run[i:i + size])
    return {token for token in tokens if token not in _STOP and len(token) >= 2}


def _concept_tokens(text: object) -> set[str]:
    raw = str(text or "").casefold()
    tokens = _tokens(raw)
    for chinese, synonyms in _CONCEPTS.items():
        if chinese in raw:
            tokens.update(synonyms)
    return tokens


def _repo_blob(repo: Any) -> str:
    parts = (
        getattr(repo, "full_name", ""),
        getattr(repo, "description", ""),
        " ".join(str(t) for t in (getattr(repo, "topics", None) or [])),
        getattr(repo, "paired_paper", ""),
        (getattr(repo, "readme_excerpt", "") or "")[:5000],
    )
    return "\n".join(str(p or "") for p in parts)


def _repo_score(repo: Any, title: str, core: str, applications: str) -> float:
    name = clean_url(getattr(repo, "full_name", ""))
    slug = name.rsplit("/", 1)[-1] if name else ""
    blob = _repo_blob(repo)
    blob_cf = blob.casefold()

    score = 0.0
    lowered = " ".join((title, core, applications)).casefold()
    if name and name.casefold() in lowered:
        score += 60.0
    elif (len(slug) >= 5 and slug.casefold() not in _GENERIC_SLUGS
          and re.search(rf"(?<![a-z0-9]){re.escape(slug.casefold())}(?![a-z0-9])", lowered)):
        score += 45.0

    parts = (
        (_concept_tokens(title), 6.0),
        (_concept_tokens(core), 3.0),
        (_tokens(applications), 0.3),
    )
    for tokens, weight in parts:
        for token in tokens:
            if token in blob_cf:
                score += weight

    if _NOISE_RE.search(blob):
        score -= 10.0
    score += min(float(getattr(repo, "quality_score", 0) or 0), 10) * 0.4
    score += math.log10(max(int(getattr(repo, "stars", 0) or 0), 1)) * 0.5
    return score


def _section_text(text: str, heading: str) -> str:
    match = re.search(rf"(?ms)^##\s+{re.escape(heading)}\s*\n(.*?)(?=^##\s|\Z)", text)
    return match.group(1).strip() if match else ""


def choose_anchor_repo(text: str, repos: Iterable[Any]) -> Any | None:
    """選出與技術內文最相關的當日 repo；完全沒提到時用_metadata 分數最高者。"""
    anchors = [r for r in repos if clean_url(getattr(r, "html_url", ""))]
    if not anchors:
        return None

    lines = str(text or "").splitlines()
    title = lines[0] if lines else ""
    rationale = ""
    for line in lines:
        if line.startswith("- 選題理由："):
            rationale = line.split("：", 1)[-1]
            break
    principle = _section_text(str(text or ""), "一、架構原理與核心機制")
    if not principle:
        principle = "\n".join(lines)
    core = "\n".join((rationale, principle))
    applications = " ".join(
        _section_text(str(text or ""), heading)
        for heading in (
            "二、海事領域應用（含實際例子）",
            "三、醫療領域應用（含實際例子）",
            "四、其他產業應用（含實際例子）",
        )
    )
    scored = [
        (_repo_score(repo, title, core, applications), index, repo)
        for index, repo in enumerate(anchors)
    ]
    scored.sort(key=lambda row: (-row[0], row[1]))
    return scored[0][2]


def paper_reference_urls(paper: Any) -> list[str]:
    urls = [
        getattr(paper, "url", ""),
        getattr(paper, "pdf_url", ""),
    ]
    doi = clean_url(getattr(paper, "doi", ""))
    if doi:
        urls.append(f"https://doi.org/{doi}")
    arxiv_id = clean_url(getattr(paper, "arxiv_id", ""))
    if arxiv_id:
        urls.append(f"https://arxiv.org/abs/{arxiv_id}")
    return [clean_url(u) for u in urls if clean_url(u).startswith("http")]


def paper_is_related(paper: Any, text: str) -> bool:
    """只有標題與技術內文明確相關的論文才准進參考來源。"""
    title = str(getattr(paper, "title", "") or "").strip()
    if not title:
        return False
    body = normalize_text(text)
    normalized = normalize_text(title)
    if normalized and normalized in body:
        return True
    title_tokens = _tokens(title)
    if not title_tokens:
        return False
    hits = sum(1 for token in title_tokens if token in body)
    return hits >= max(2, math.ceil(len(title_tokens) * 0.5))


def clean_references(
    text: str,
    refs: Iterable[object],
    repos: Iterable[Any],
    papers: Iterable[Any],
) -> list[str]:
    """只留下當日相關論文與锚點 repo，其餘一律剔除。"""
    anchor = choose_anchor_repo(text, repos)
    allowed: set[str] = set()
    if anchor is not None:
        allowed.add(clean_url(getattr(anchor, "html_url", "")))

    for paper in papers:
        if paper_is_related(paper, text):
            allowed.update(paper_reference_urls(paper))

    kept: list[str] = []
    for raw in refs:
        url = clean_url(raw)
        if url.startswith("http") and url in allowed and url not in kept:
            kept.append(url)

    if anchor is not None:
        anchor_url = clean_url(getattr(anchor, "html_url", ""))
        if anchor_url not in kept:
            kept.insert(0, anchor_url)
    return kept[:6]


def anchor_note(repo: Any) -> str:
    """產生不含 URL 的錨點說明；避免 GitHub 出現在參考來源以外。"""
    name = clean_url(getattr(repo, "full_name", "")) or clean_url(getattr(repo, "html_url", ""))
    return (
        f"{ANCHOR_MARKER}以當日 GitHub 專案 {name} 做為相近實作錨點"
        "（連結列於參考來源），對照本文的相關模組與資料流。"
    )


def strip_anchor_note(text: str) -> str:
    return re.sub(rf"\s*{re.escape(ANCHOR_MARKER)}.*$", "", str(text or "")).rstrip()


def with_anchor_note(rationale: object, repo: Any) -> str:
    return f"{strip_anchor_note(rationale)} {anchor_note(repo)}".strip()[:1200]


def apply_anchor_note(text: str, repo: Any) -> str:
    """更新選題理由列，重複執行不會疊加。"""
    pattern = re.compile(r"(?m)^- 選題理由：.*$")
    if not pattern.search(text):
        return text
    rationale = pattern.search(text).group(0).split("：", 1)[-1]
    return pattern.sub(f"- 選題理由：{with_anchor_note(rationale, repo)}", text, count=1)


def has_github_outside_refs(text: str) -> bool:
    """檢查參考來源以外是否還有 GitHub URL。"""
    without_refs = re.sub(r"(?ms)^## 參考來源\s*\n.*?(?=^##\s|\Z)", "", text)
    return bool(_GITHUB_RE.search(without_refs))
