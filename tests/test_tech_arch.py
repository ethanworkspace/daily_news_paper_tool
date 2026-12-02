from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from core import tech_arch
from core.models import DailyBundle, TechArchItem
from report.daily_reporter import render_tech_markdown
from tools.audit_final import _digest_tech_section
from tools.build_tech_anchor_registry import CURATED_REPOS, PINNED


META = {
    "full_name": "example/ai-repo",
    "html_url": "https://github.com/example/ai-repo",
    "description": "English raw description that must not be copied verbatim",
    "stars": 12345,
    "language": "Python",
    "topics": ["rag", "python"],
    "readme_excerpt": "Retrieval augmented generation with vector embeddings and citations.",
    "paper_urls": [
        "https://arxiv.org/abs/2401.00001",
        "https://arxiv.org/abs/2401.00002",
        "https://arxiv.org/abs/2401.00003",
        "https://doi.org/10.1234/example",
        "https://example.com/not-a-method-paper",
    ],
    "sections": {
        "what": "A retrieval augmented generation framework.",
        "tech": "Vector embeddings and citations.",
        "architecture": "Documents, index, retrieval, generation.",
    },
}


class TestTechArchRegistry(unittest.TestCase):
    def test_pinned_anchors_are_unique_and_curated(self) -> None:
        pinned = list(PINNED.values())
        self.assertEqual(len(pinned), len(set(pinned)))
        for full_name in pinned:
            self.assertIn(full_name, CURATED_REPOS)

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.registry_path = Path(self.tmp.name) / "registry.json"
        self.registry_path.write_text(
            json.dumps({"2026-12-01": META}, ensure_ascii=False), encoding="utf-8"
        )

    def test_registry_is_sole_anchor_and_keeps_all_method_papers(self) -> None:
        with patch.object(tech_arch, "REGISTRY_PATH", self.registry_path):
            registry = tech_arch.load_registry()
            data = tech_arch.build_tech("2026-12-01", registry["2026-12-01"])
        tech = TechArchItem(**data).validate()
        self.assertEqual(
            tech.reference_urls,
            [
                META["html_url"],
                "https://arxiv.org/abs/2401.00001",
                "https://arxiv.org/abs/2401.00002",
                "https://arxiv.org/abs/2401.00003",
                "https://doi.org/10.1234/example",
            ],
        )
        self.assertEqual(tech.related_repos, [META["html_url"]])
        self.assertIn(META["full_name"], tech.principle)
        for field in ("applications_maritime", "applications_medical", "applications_general"):
            self.assertIn(META["full_name"], getattr(tech, field))
        self.assertNotIn(META["description"], tech.principle)
        for marker in tech_arch.LAYER_TITLES:
            self.assertIn(marker, tech.principle)

    def test_rendered_article_has_repo_url_only_in_references(self) -> None:
        with patch.object(tech_arch, "REGISTRY_PATH", self.registry_path):
            registry = tech_arch.load_registry()
            data = tech_arch.build_tech("2026-12-01", registry["2026-12-01"])
        tech = TechArchItem(**data).validate()
        md = render_tech_markdown(tech, DailyBundle(date="2026-12-01"))
        body, refs = md.split("## 參考來源", 1)
        self.assertNotIn("github.com/", body)
        self.assertIn(META["html_url"], refs)
        self.assertNotIn("## 對應 GitHub Repo", md)

    def test_digest_section_keeps_subheadings(self) -> None:
        text = "\n".join([
            "## AI 架構深度拆解（1）",
            "### Example 架構",
            f"- 選題理由：{META['full_name']}",
            "",
            "## 驗收摘要",
            "- done",
        ])
        section = _digest_tech_section(text)
        self.assertIn(META["full_name"], section)
        self.assertNotIn("驗收摘要", section)


if __name__ == "__main__":
    unittest.main()
