#!/usr/bin/env python3
"""Unit tests for search_pings.py (no network)."""

from __future__ import annotations

import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

import search_pings as sp


ATOM_OK = """<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <title>Test</title>
  <id>https://www.kavehrs.com/feed.xml</id>
  <updated>2026-12-05T00:00:00Z</updated>
  <link href="https://www.kavehrs.com/feed.xml" rel="self" type="application/atom+xml"/>
  <link href="https://pubsubhubbub.appspot.com/" rel="hub"/>
  <entry>
    <title>One</title>
    <id>https://www.kavehrs.com/blog/one/</id>
    <updated>2026-12-05T00:00:00Z</updated>
  </entry>
</feed>
"""


class ArticleSlotTests(unittest.TestCase):
    def test_starts_at_oldest_and_clamps_at_newest(self):
        start = datetime(2026, 12, 5, 20, 0, 0, tzinfo=timezone.utc)
        self.assertEqual(sp.article_slot_index(start, start, 10), 0)
        self.assertEqual(sp.article_slot_index(start + timedelta(hours=1), start, 10), 1)
        self.assertEqual(sp.article_slot_index(start + timedelta(hours=9), start, 10), 9)
        self.assertEqual(sp.article_slot_index(start + timedelta(hours=100), start, 10), 9)

    def test_select_article_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            blog = Path(tmp)
            for name, day in [
                ("2020-01-02-newer.md", "2020-01-02"),
                ("2019-01-01-older.md", "2019-01-01"),
                ("2021-06-15-newest.md", "2021-06-15"),
                ("skip-redirect.md", "2018-01-01"),
                ("2099-01-01-future.md", "2099-01-01 06:00:00 +0000"),
            ]:
                layout = "redirect" if "redirect" in name else "post"
                (blog / name).write_text(
                    f"---\nlayout: {layout}\ntitle: \"{name}\"\ndate: {day}\n---\nbody\n",
                    encoding="utf-8",
                )
            now = datetime(2026, 12, 15, 14, 0, 0, tzinfo=timezone.utc)
            articles = sp.list_published_articles(blog_dir=blog, now=now)
            self.assertEqual([a.slug for a in articles], ["2019-01-01-older", "2020-01-02-newer", "2021-06-15-newest"])
            start = datetime(2026, 12, 5, 20, 0, 0, tzinfo=timezone.utc)
            self.assertEqual(sp.select_article(articles, start, start).slug, "2019-01-01-older")
            self.assertEqual(
                sp.select_article(articles, start + timedelta(hours=2), start).slug,
                "2021-06-15-newest",
            )
            self.assertEqual(
                sp.select_article(articles, start + timedelta(hours=99), start).slug,
                "2021-06-15-newest",
            )
            future_visible = sp.list_published_articles(
                blog_dir=blog,
                now=datetime(2099, 1, 1, 7, 0, 0, tzinfo=timezone.utc),
            )
            self.assertIn("2099-01-01-future", [a.slug for a in future_visible])


class FeedValidationTests(unittest.TestCase):
    def test_valid_atom_with_hub_and_self(self):
        self.assertEqual(sp.validate_atom_feed(ATOM_OK), [])

    def test_missing_hub_is_invalid(self):
        bad = ATOM_OK.replace('rel="hub"', 'rel="alternate"')
        problems = sp.validate_atom_feed(bad)
        self.assertTrue(any("hub" in p for p in problems))


class DryRunTests(unittest.TestCase):
    def test_websub_and_indexnow_dry_run_skip_network(self):
        r1 = sp.ping_websub(dry_run=True)
        r2 = sp.ping_indexnow(["https://www.kavehrs.com/feed.xml"], dry_run=True)
        self.assertTrue(r1.ok and r1.dry_run)
        self.assertTrue(r2.ok and r2.dry_run)

    def test_cli_feed_dry_run_exit_zero(self):
        code = sp.main(["--mode", "feed", "--dry-run"])
        self.assertEqual(code, 0)

    def test_cli_article_dry_run_uses_repo_blog(self):
        code = sp.main(["--mode", "article", "--dry-run", "--now", "2026-12-05T20:30:00+00:00"])
        self.assertEqual(code, 0)


class ModeResolutionTests(unittest.TestCase):
    def test_auto_mode_by_minute(self):
        feed_time = datetime(2026, 12, 5, 21, 0, tzinfo=timezone.utc)
        article_time = datetime(2026, 12, 5, 21, 30, tzinfo=timezone.utc)
        self.assertEqual(sp.resolve_mode("auto", feed_time), "feed")
        self.assertEqual(sp.resolve_mode("auto", article_time), "article")
        self.assertEqual(sp.resolve_mode("feed", article_time), "feed")


if __name__ == "__main__":
    unittest.main()
