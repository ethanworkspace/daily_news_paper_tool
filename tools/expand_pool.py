"""只擴充候選池的新聞與 repo，保留既有論文候選，避免重抓 OpenAlex。"""
from __future__ import annotations

import json
import sys
from pathlib import Path

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from core.dedupe import make_keys  # noqa: E402
from tools.global_dedupe_repair import (  # noqa: E402
    POOL_PATH,
    NewsItem,
    RepoItem,
    all_days,
    dict_to_item,
    fetch_news_pool,
    fetch_repo_pool,
    item_to_dict,
    keys_of,
)


def main() -> None:
    payload = json.loads(POOL_PATH.read_text(encoding="utf-8"))
    days = all_days()

    print("[expand] fetching news", flush=True)
    news = fetch_news_pool(days)
    print("[expand] fetching repos", flush=True)
    repos = fetch_repo_pool()

    for day in days:
        merged: list[dict] = []
        seen: set[str] = set()
        for raw in payload["news"].get(day, []) + [item_to_dict(i) for i in news.get(day, [])]:
            item = dict_to_item(NewsItem, raw)
            keys = make_keys(url=item.url, title=item.title)
            if not keys or any(k in seen for k in keys):
                continue
            seen.update(keys)
            merged.append(raw)
        payload["news"][day] = merged

    repo_merged: list[dict] = []
    repo_seen: set[str] = set()
    for raw in payload["repos"] + [item_to_dict(i) for i in repos]:
        item = dict_to_item(RepoItem, raw)
        keys = keys_of(item)
        if not keys or any(k in repo_seen for k in keys):
            continue
        repo_seen.update(keys)
        repo_merged.append(raw)
    payload["repos"] = repo_merged

    POOL_PATH.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    print(
        f"[expand] saved papers={len(payload['papers'])} repos={len(payload['repos'])} "
        f"news={sum(len(v) for v in payload['news'].values())}",
        flush=True,
    )


if __name__ == "__main__":
    main()
