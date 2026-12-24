import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import refresh_profile as profile


class RefreshTests(unittest.TestCase):
    def test_markers_only_and_idempotent(self):
        doc = "intro\n<!-- BEGIN: releases -->\nold\n<!-- END: releases -->\noutro\n"
        updated = profile.replace_block(doc, "releases", ["new"], "_none_")
        self.assertEqual(updated, doc.replace("\nold\n", "\nnew\n"))
        self.assertEqual(profile.replace_block(updated, "releases", ["new"], "_none_"), updated)
        with self.assertRaises(ValueError):
            profile.replace_block(doc + doc, "releases", [], "_none_")

    def test_remote_titles_are_not_raw_markdown(self):
        escaped = profile.safe_text("x\n<script> [link](https://example.com) *bold*")
        self.assertNotIn("<script>", escaped)
        self.assertNotIn("\n", escaped)
        self.assertIn(r"\[link\]", escaped)
        self.assertIn(r"\*bold\*", escaped)

    def test_all_feed_blocks_and_static_text(self):
        doc = ("header\n<!-- BEGIN: releases -->\nold\n<!-- END: releases -->\n"
               "middle\n<!-- BEGIN: commits -->\nold\n<!-- END: commits -->\n"
               "<!-- BEGIN: upstream -->\nold\n<!-- END: upstream -->\nfooter\n")
        with patch.object(profile, "release_rows", return_value=["- release"]), \
             patch.object(profile, "commit_rows", return_value=["- commit"]), \
             patch.object(profile, "upstream_rows", return_value=["- PR"]):
            updated = profile.refresh(doc)
            self.assertIn("header", updated)
            self.assertIn("middle", updated)
            self.assertIn("footer", updated)
            self.assertEqual(updated.count("\nold\n"), 0)
            self.assertEqual(profile.refresh(updated), updated)

    def test_failed_refresh_preserves_last_snapshot(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "README.md"
            path.write_text("last good snapshot\n", encoding="utf-8")
            with patch.object(profile, "README", path), \
                 patch.object(profile, "release_rows", side_effect=RuntimeError("offline")):
                with self.assertRaises(RuntimeError):
                    profile.main()
            self.assertEqual(path.read_text(encoding="utf-8"), "last good snapshot\n")


if __name__ == "__main__":
    unittest.main()
