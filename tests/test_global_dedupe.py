import tempfile
import unittest
from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path

from collectors.news_engine import NewsEngine
from collectors.news_parse import RawNews
from collectors.paper_engine import PaperEngine
from collectors.paper_parse import PaperCandidate
from collectors.repo_engine import RepoEngine
from collectors.repo_parse import RepoCandidate
from core.dedupe import TitleIndex, make_keys
from core.history import collect_history_index
from core.models import TechArchItem
from core.tech_refs import clean_references, choose_anchor_repo, tech_text
from pipeline import DailyPipeline
from report.daily_reporter import render_tech_markdown
from core.models import DailyBundle

NOW = datetime(2026, 11, 30, 12, 0, tzinfo=timezone.utc)


class TestHistoryIndex(unittest.TestCase):
    def test_collect_history_index_reads_urls_titles_doi_arxiv_and_repo(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            day = root / "1" / "2026-11-20"
            day.mkdir(parents=True)
            (day / "01_新聞_10篇.md").write_text(
                "# 每日 AI 匯報\n## 1. AI 新聞標題\n- URL：https://example.com/news/1\n",
                encoding="utf-8",
            )
            (day / "02_論文_1.md").write_text(
                "# 論文 1：深度學習論文\n- DOI：10.1234/example\n- arXiv：2401.00001\n",
                encoding="utf-8",
            )
            (day / "03_專案_1.md").write_text(
                "# GitHub 專案 1：owner/repo-name\n- URL：https://github.com/owner/repo-name\n",
                encoding="utf-8",
            )
            keys, titles = collect_history_index(root)
            self.assertIn("url:https://example.com/news/1", keys)
            self.assertIn("doi:10.1234/example", keys)
            self.assertIn("arxiv:2401.00001", keys)
            self.assertIn("repo:owner/repo-name", keys)
            self.assertIn("AI 新聞標題", titles)

    def test_exclude_day_skips_its_own_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            day = root / "1" / "2026-11-20"
            day.mkdir(parents=True)
            (day / "01_新聞_10篇.md").write_text(
                "## 1. Only This Day\n- URL：https://example.com/only\n", encoding="utf-8"
            )
            keys, _ = collect_history_index(root, exclude_day="2026-11-20")
            self.assertEqual(keys, set())

    def test_title_index_detects_near_duplicate(self):
        index = TitleIndex(["Large Language Models for Maritime Safety"])
        self.assertTrue(index.similar("Large Language Models for Maritime Safety!"))
        self.assertFalse(index.similar("今天天氣很好"))


class TestEngineHistoricalExclusion(unittest.TestCase):
    def test_news_engine_rejects_historical_url_and_title(self):
        engine = NewsEngine(
            bing_enabled=False,
            feeds=[],
            queries=[],
            history_keys=set(make_keys(url="https://example.com/old", title="Old AI Story")),
            history_titles=["Old AI Story"],
        )
        raw = [
            RawNews(
                title="Old AI Story",
                url="https://example.com/new",
                snippet="Artificial intelligence news for testing",
                published_raw=format_datetime(NOW, usegmt=True),
                hint="general",
            ),
            RawNews(
                title="Fresh Development in Artificial Intelligence",
                url="https://example.com/fresh",
                snippet="Artificial intelligence news for testing",
                published_raw=format_datetime(NOW, usegmt=True),
                hint="general",
            ),
        ]
        kept, rejected = engine._filter(raw, NOW)
        self.assertEqual([i.title for i in kept], ["Fresh Development in Artificial Intelligence"])
        self.assertIn("historical_duplicate", {r["reason"] for r in rejected})

    def test_paper_engine_rejects_historical_doi(self):
        engine = PaperEngine(
            queries=[],
            history_keys=set(make_keys(doi="10.1234/already-used")),
        )
        candidates = [
            PaperCandidate(
                title="A New AI Study",
                url="https://example.org/paper-new",
                published_at=NOW,
                doi="10.1234/already-used",
                abstract="We study artificial intelligence and deep learning.",
                journal="Ocean Engineering",
            ),
            PaperCandidate(
                title="Another AI Study",
                url="https://example.org/paper-fresh",
                published_at=NOW,
                doi="10.1234/fresh",
                abstract="We study artificial intelligence and machine learning.",
                journal="Ocean Engineering",
            ),
        ]
        kept, rejected = engine._filter_and_dedupe(candidates, NOW)
        self.assertEqual([i.title for i in kept], ["Another AI Study"])
        self.assertIn("historical_duplicate", {r["reason"] for r in rejected})

    def test_repo_engine_rejects_historical_repo_name(self):
        engine = RepoEngine(
            queries=[],
            history_keys=set(make_keys(repo="owner/already-used")),
        )
        candidates = [
            RepoCandidate(
                full_name="owner/already-used",
                html_url="https://github.com/owner/already-used",
                description="Machine learning toolkit",
                updated_at=NOW,
                topics=["machine-learning"],
            ),
            RepoCandidate(
                full_name="owner/fresh-repo",
                html_url="https://github.com/owner/fresh-repo",
                description="Deep learning toolkit",
                updated_at=NOW,
                topics=["deep-learning"],
            ),
        ]
        kept, rejected = engine._filter_and_dedupe(candidates, NOW)
        self.assertEqual([i.full_name for i in kept], ["owner/fresh-repo"])
        self.assertIn("historical_duplicate", {r["reason"] for r in rejected})


class TestTechRepoAnchor(unittest.TestCase):
    class Repo:
        def __init__(self, full_name="owner/maritime-ai", *, quality_score=0, stars=0):
            self.full_name = full_name
            self.html_url = f"https://github.com/{full_name}"
            self.description = "maritime ai perception and reasoning"
            self.topics = ["ai", "maritime"]
            self.readme_excerpt = "computer vision and agent reasoning"
            self.quality_score = quality_score
            self.stars = stars
            self.paired_paper = ""

    def _data(self):
        return {
            "name": "多模態 AI 代理架構",
            "principle": "輸入與感知層、推理層、工具層、記憶層與輸出治理層。",
            "applications_maritime": "港口異常偵測與船舶維修助理。",
            "applications_medical": "影像報告草稿與臨床流程代理。",
            "reference_urls": ["https://arxiv.org/abs/2401.00001"],
            "rationale": "今日代表性架構。",
        }

    def test_anchor_requires_repo(self):
        with self.assertRaises(RuntimeError):
            DailyPipeline._anchor_tech_to_repo(self._data(), [])

    def test_anchor_injects_repo_url_only_into_references(self):
        repo = self.Repo()
        data = DailyPipeline._anchor_tech_to_repo(self._data(), [repo])
        self.assertEqual(data["reference_urls"][0], repo.html_url)
        self.assertEqual(data["related_repos"], [repo.html_url])
        self.assertIn(repo.full_name, data["rationale"])
        self.assertNotIn("github.com/", data["rationale"])

    def test_anchor_prefers_repo_named_in_tech_text(self):
        data = self._data()
        data["principle"] += " 實作錨點：owner/maritime-ai。"
        mentioned = self.Repo("owner/maritime-ai", quality_score=1)
        stronger = self.Repo("owner/high-quality", quality_score=10, stars=999999)
        self.assertIs(choose_anchor_repo(tech_text(data), [stronger, mentioned]), mentioned)

    def test_clean_references_drops_unrelated_urls(self):
        data = self._data()
        data["principle"] += " 核心依據為 Knowledge-Driven Hull Form Design 論文。"
        repo = self.Repo()
        paper = type("Paper", (), {
            "title": "Knowledge-Driven Hull Form Design",
            "url": "https://doi.org/10.1234/hull",
            "pdf_url": "",
            "doi": "10.1234/hull",
            "arxiv_id": "",
        })()
        refs = [
            repo.html_url,
            "https://doi.org/10.1234/hull",
            "https://news.google.com/rss/articles/random",
            "https://github.com/other-day/unrelated-repo",
        ]
        kept = clean_references(tech_text(data), refs, [repo], [paper])
        self.assertEqual(kept, [repo.html_url, "https://doi.org/10.1234/hull"])

    def test_renderer_keeps_repo_only_in_references(self):
        repo = self.Repo()
        tech = TechArchItem(**DailyPipeline._anchor_tech_to_repo(self._data(), [repo]))
        md = render_tech_markdown(tech, DailyBundle(date="2026-11-30"))
        self.assertNotIn("## 對應 GitHub Repo", md)
        self.assertIn("## 參考來源", md)
        ref_section = md.split("## 參考來源", 1)[1]
        self.assertIn(repo.html_url, ref_section)
        body = md.split("## 參考來源", 1)[0]
        self.assertNotIn("github.com/", body)


if __name__ == "__main__":
    unittest.main()
