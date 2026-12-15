#!/usr/bin/env python3
"""Scheduled search-engine pings for kavehrs.com (WebSub + IndexNow).

Facts (do not invent APIs):
- Google retired its free sitemap/RSS ping endpoint in 2023. There is no
  general Google URL-ping API. This script notifies Google-related feed
  subscribers only via WebSub (PubSubHubbub) against the Atom feed.
- Bing retired its sitemap ping endpoint. Bing (and other IndexNow
  participants such as Yandex/Seznam) are notified via IndexNow
  (https://api.indexnow.org/indexnow).

Schedule (handled by .github/workflows/search-pings.yml):
- :00 UTC — publish the Atom feed via WebSub and IndexNow the feed URL
- :30 UTC — IndexNow exactly one published article URL
            (oldest → newest; then stay on newest)

Article slot selection is stateless and deterministic:
  n = whole hours since START
  index = min(n, N - 1) over published `_blog/` notes sorted by date ascending
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
BLOG_DIR = ROOT / "_blog"

SITE = "https://www.kavehrs.com"
FEED_URL = f"{SITE}/feed.xml"
SITEMAP_URL = f"{SITE}/sitemap.xml"
WEBSUB_HUB = "https://pubsubhubbub.appspot.com/"
INDEXNOW_ENDPOINT = "https://api.indexnow.org/indexnow"
INDEXNOW_KEY = "c8e4f0a1b2d39567e8f1a0c4b7d6e529"
INDEXNOW_KEY_LOCATION = f"{SITE}/{INDEXNOW_KEY}.txt"

# Fixed epoch for the article rotation. Hour 0 pings the oldest published note.
START = datetime(2026, 12, 5, 20, 0, 0, tzinfo=timezone.utc)

UA = "kavehrs-search-pings/1.0 (+https://www.kavehrs.com/; me@kavehrs.com)"
FRONT_MATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)


@dataclass(frozen=True)
class Article:
    path: Path
    date: datetime
    slug: str
    url: str
    title: str


@dataclass(frozen=True)
class HttpResult:
    target: str
    method: str
    status: int | None
    ok: bool
    detail: str
    dry_run: bool = False


def parse_front_matter(text: str) -> dict[str, str]:
    """Minimal YAML-ish front-matter reader (no dependency beyond the stdlib)."""
    match = FRONT_MATTER_RE.match(text)
    if not match:
        return {}
    data: dict[str, str] = {}
    for raw in match.group(1).splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        if key.startswith("-") or " " in key:
            continue
        value = value.strip().strip("\"'")
        if key and key not in data:
            data[key] = value
    return data


def parse_post_date(raw: str, fallback_name: str) -> datetime | None:
    raw = (raw or "").strip().strip("\"'")
    if not raw:
        # Prefer filename date YYYY-MM-DD-...
        m = re.match(r"(\d{4}-\d{2}-\d{2})", fallback_name)
        if not m:
            return None
        raw = m.group(1)
    for fmt in ("%Y-%m-%d %H:%M:%S %z", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
        try:
            dt = datetime.strptime(raw, fmt)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return dt
        except ValueError:
            continue
    return None


def is_published_note(meta: dict[str, str]) -> bool:
    layout = (meta.get("layout") or "post").strip().lower()
    if layout == "redirect":
        return False
    if (meta.get("published") or "true").strip().lower() in {"false", "0", "no"}:
        return False
    if (meta.get("noindex") or "").strip().lower() in {"true", "1", "yes"}:
        return False
    return True


def list_published_articles(
    blog_dir: Path = BLOG_DIR,
    site: str = SITE,
    *,
    now: datetime | None = None,
) -> list[Article]:
    """Return visible notes, skipping future-dated files (matches site future: false)."""
    articles: list[Article] = []
    if blog_dir.is_dir():
        cutoff = now or datetime.now(timezone.utc)
        if cutoff.tzinfo is None:
            cutoff = cutoff.replace(tzinfo=timezone.utc)
        for path in sorted(blog_dir.glob("*.md")) + sorted(blog_dir.glob("*.markdown")):
            text = path.read_text(encoding="utf-8")
            meta = parse_front_matter(text)
            if not is_published_note(meta):
                continue
            date = parse_post_date(meta.get("date", ""), path.name)
            if date is None:
                continue
            if date.tzinfo is None:
                date = date.replace(tzinfo=timezone.utc)
            if date > cutoff:
                continue
            slug = path.stem
            title = meta.get("title") or slug
            url = f"{site.rstrip('/')}/blog/{slug}/"
            articles.append(Article(path=path, date=date, slug=slug, url=url, title=title))
    articles.sort(key=lambda a: (a.date, a.slug))
    return articles


def article_slot_index(now: datetime, start: datetime, count: int) -> int:
    if count <= 0:
        raise ValueError("no published articles")
    if now.tzinfo is None:
        now = now.replace(tzinfo=timezone.utc)
    if start.tzinfo is None:
        start = start.replace(tzinfo=timezone.utc)
    elapsed = max(0, int((now - start).total_seconds()))
    n = elapsed // 3600
    return min(n, count - 1)


def select_article(articles: list[Article], now: datetime, start: datetime = START) -> Article:
    idx = article_slot_index(now, start, len(articles))
    return articles[idx]


def http_request(
    url: str,
    *,
    method: str = "GET",
    data: bytes | None = None,
    headers: dict[str, str] | None = None,
    dry_run: bool = False,
    label: str = "",
) -> HttpResult:
    target = label or url
    hdrs = {"User-Agent": UA}
    if headers:
        hdrs.update(headers)
    if dry_run:
        preview = ""
        if data:
            preview = data.decode("utf-8", errors="replace")[:300]
        detail = f"dry-run skipped; would {method} {url}"
        if preview:
            detail += f" body={preview!r}"
        print(f"[dry-run] {method} {target}")
        return HttpResult(target=target, method=method, status=None, ok=True, detail=detail, dry_run=True)

    req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read(4000).decode("utf-8", errors="replace")
            status = getattr(resp, "status", None) or resp.getcode()
            detail = body.strip().replace("\n", " ")[:240] or resp.reason
            ok = 200 <= int(status) < 300
            print(f"[{status}] {method} {target} — {detail}")
            return HttpResult(target=target, method=method, status=int(status), ok=ok, detail=detail)
    except urllib.error.HTTPError as exc:
        body = exc.read(4000).decode("utf-8", errors="replace") if exc.fp else ""
        detail = (body.strip() or exc.reason or "").replace("\n", " ")[:240]
        # IndexNow often returns 202 Accepted for queued URLs.
        ok = exc.code in {200, 201, 202}
        print(f"[{exc.code}] {method} {target} — {detail}")
        return HttpResult(target=target, method=method, status=exc.code, ok=ok, detail=detail)
    except (urllib.error.URLError, TimeoutError) as exc:
        detail = f"{type(exc).__name__}: {exc}"
        print(f"[ERR] {method} {target} — {detail}", file=sys.stderr)
        return HttpResult(target=target, method=method, status=None, ok=False, detail=detail)


def ping_websub(feed_url: str = FEED_URL, hub: str = WEBSUB_HUB, dry_run: bool = False) -> HttpResult:
    body = urllib.parse.urlencode({"hub.mode": "publish", "hub.url": feed_url}).encode("utf-8")
    return http_request(
        hub,
        method="POST",
        data=body,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        dry_run=dry_run,
        label=f"WebSub publish {feed_url}",
    )


def ping_indexnow(
    urls: Iterable[str],
    *,
    host: str = "www.kavehrs.com",
    key: str = INDEXNOW_KEY,
    key_location: str = INDEXNOW_KEY_LOCATION,
    endpoint: str = INDEXNOW_ENDPOINT,
    dry_run: bool = False,
) -> HttpResult:
    url_list = list(urls)
    payload = {
        "host": host,
        "key": key,
        "keyLocation": key_location,
        "urlList": url_list,
    }
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    return http_request(
        endpoint,
        method="POST",
        data=data,
        headers={"Content-Type": "application/json; charset=utf-8"},
        dry_run=dry_run,
        label=f"IndexNow {len(url_list)} url(s)",
    )


def validate_atom_feed(xml_text: str, expected_self: str = FEED_URL) -> list[str]:
    """Return a list of validation problems (empty means OK)."""
    problems: list[str] = []
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as exc:
        return [f"XML parse error: {exc}"]

    ns = {"atom": "http://www.w3.org/2005/Atom"}
    if root.tag not in {"{http://www.w3.org/2005/Atom}feed", "feed"}:
        problems.append(f"root element is {root.tag!r}, expected Atom <feed>")

    def findall(tag: str):
        return root.findall(f"atom:{tag}", ns) + root.findall(tag)

    if not findall("title"):
        problems.append("missing <title>")
    if not findall("id"):
        problems.append("missing <id>")
    if not findall("updated"):
        problems.append("missing <updated>")

    links = findall("link")
    rels = {}
    for link in links:
        rel = link.attrib.get("rel", "alternate")
        href = link.attrib.get("href", "")
        rels.setdefault(rel, []).append(href)

    if "self" not in rels:
        problems.append("missing rel=self link")
    elif expected_self and expected_self not in rels["self"]:
        problems.append(f"rel=self href {rels['self']!r} does not include {expected_self}")

    if "hub" not in rels:
        problems.append("missing rel=hub link (required for WebSub)")
    elif WEBSUB_HUB.rstrip("/") not in {h.rstrip("/") for h in rels["hub"]}:
        problems.append(f"rel=hub should include {WEBSUB_HUB}, got {rels['hub']!r}")

    entries = findall("entry")
    if not entries:
        problems.append("feed has no <entry> elements")

    return problems


def fetch_text(url: str, dry_run: bool = False) -> tuple[str | None, HttpResult]:
    if dry_run and url.startswith("http"):
        return None, HttpResult(
            target=url, method="GET", status=None, ok=True, detail="dry-run skip fetch", dry_run=True
        )
    if url.startswith("file:"):
        path = Path(urllib.parse.urlparse(url).path)
        text = path.read_text(encoding="utf-8")
        return text, HttpResult(target=str(path), method="GET", status=200, ok=True, detail="local file")

    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            text = resp.read().decode("utf-8", errors="replace")
            status = int(getattr(resp, "status", None) or resp.getcode())
            print(f"[{status}] GET {url} — {len(text)} bytes")
            return text, HttpResult(target=url, method="GET", status=status, ok=200 <= status < 300, detail=f"{len(text)} bytes")
    except urllib.error.HTTPError as exc:
        detail = (exc.reason or str(exc)).replace("\n", " ")[:240]
        print(f"[{exc.code}] GET {url} — {detail}", file=sys.stderr)
        return None, HttpResult(target=url, method="GET", status=exc.code, ok=False, detail=detail)
    except (urllib.error.URLError, TimeoutError) as exc:
        detail = f"{type(exc).__name__}: {exc}"
        print(f"[ERR] GET {url} — {detail}", file=sys.stderr)
        return None, HttpResult(target=url, method="GET", status=None, ok=False, detail=detail)


def run_feed_ping(
    *,
    dry_run: bool,
    feed_url: str = FEED_URL,
    validate_local: Path | None = None,
    validate_live: bool = False,
) -> int:
    print(f"mode=feed dry_run={dry_run}")
    print("Google: WebSub only (no general Google URL/sitemap ping API since 2023).")
    print("Bing/others: IndexNow of the Atom feed URL (+ sitemap).")

    if validate_local is not None:
        xml_text = validate_local.read_text(encoding="utf-8")
        problems = validate_atom_feed(xml_text, expected_self=feed_url)
        if problems:
            for p in problems:
                print(f"FEED_INVALID: {p}", file=sys.stderr)
            return 1
        print(f"FEED_VALID local {validate_local} ({xml_text.count('<entry>')} entries)")

    if validate_live and not dry_run:
        text, fetch_result = fetch_text(feed_url, dry_run=False)
        if not fetch_result.ok or text is None:
            print(f"FEED_FETCH_FAILED: {fetch_result.detail}", file=sys.stderr)
            return 1
        problems = validate_atom_feed(text, expected_self=feed_url)
        if problems:
            for p in problems:
                print(f"FEED_INVALID live: {p}", file=sys.stderr)
            return 1
        print(f"FEED_VALID live {feed_url} ({text.count('<entry>')} entries)")

    results = [
        ping_websub(feed_url=feed_url, dry_run=dry_run),
        ping_indexnow([feed_url, SITEMAP_URL], dry_run=dry_run),
    ]
    return 0 if all(r.ok for r in results) else 1


def run_article_ping(*, dry_run: bool, now: datetime, blog_dir: Path = BLOG_DIR) -> int:
    articles = list_published_articles(blog_dir=blog_dir, now=now)
    if not articles:
        print("No published articles found under _blog/", file=sys.stderr)
        return 1
    idx = article_slot_index(now, START, len(articles))
    article = articles[idx]
    print(f"mode=article dry_run={dry_run}")
    print(f"START={START.isoformat()} now={now.astimezone(timezone.utc).isoformat()}")
    hours = max(0, int((now.astimezone(timezone.utc) - START).total_seconds())) // 3600
    print(f"N={len(articles)} hours_since_start={hours} index={idx}")
    print(f"selected[{idx}/{len(articles) - 1}] {article.date.date()} {article.url}")
    print(f"title={article.title}")
    print("Google: no per-URL ping API — article is not sent to Google directly.")
    print("Bing/others: IndexNow of the selected article URL.")
    result = ping_indexnow([article.url], dry_run=dry_run)
    return 0 if result.ok else 1


def resolve_mode(cli_mode: str, now: datetime) -> str:
    if cli_mode in {"feed", "article"}:
        return cli_mode
    # auto: mirror the workflow crons (:00 feed, :30 article)
    return "feed" if now.minute < 15 else "article"


def parse_now(raw: str | None) -> datetime:
    if not raw:
        return datetime.now(timezone.utc)
    raw = raw.strip()
    if raw.endswith("Z"):
        raw = raw[:-1] + "+00:00"
    dt = datetime.fromisoformat(raw)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--mode",
        choices=("auto", "feed", "article"),
        default="auto",
        help="feed = WebSub+IndexNow feed; article = one IndexNow URL; auto = by clock minute",
    )
    p.add_argument("--dry-run", action="store_true", help="Log intended pings without HTTP writes")
    p.add_argument("--now", default=None, help="Override current time (ISO-8601) for article slot math")
    p.add_argument(
        "--validate-feed",
        default=None,
        help="Path to a built Atom feed (e.g. _site/feed.xml) to validate before pinging",
    )
    p.add_argument(
        "--validate-live-feed",
        action="store_true",
        help="Fetch and validate the live Atom feed before WebSub/IndexNow (feed mode, non-dry-run)",
    )
    p.add_argument("--blog-dir", default=str(BLOG_DIR), help="Path to _blog/ for article discovery")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    now = parse_now(args.now)
    mode = resolve_mode(args.mode, now)
    blog_dir = Path(args.blog_dir)
    validate_local = Path(args.validate_feed) if args.validate_feed else None

    print("=== kavehrs.com search pings ===")
    print(f"site={SITE}")
    print(f"feed={FEED_URL}")
    print(f"indexnow_key_location={INDEXNOW_KEY_LOCATION}")
    print(f"websub_hub={WEBSUB_HUB}")

    if mode == "feed":
        return run_feed_ping(
            dry_run=args.dry_run,
            validate_local=validate_local,
            validate_live=args.validate_live_feed,
        )
    if mode == "article":
        return run_article_ping(dry_run=args.dry_run, now=now, blog_dir=blog_dir)
    raise SystemExit(f"unknown mode {mode}")


if __name__ == "__main__":
    sys.exit(main())
