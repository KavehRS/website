# Search-engine pings (WebSub + IndexNow)

Scheduled discovery pings for https://www.kavehrs.com. Implemented by:

- Atom feed: `_pages/feed.xml` → live `/feed.xml`
- Script: `.github/scripts/search_pings.py`
- Tests: `.github/scripts/test_search_pings.py`
- Workflow: `.github/workflows/search-pings.yml`

## What is (and is not) delivered to Google

| Channel | Status | What this site does |
|---|---|---|
| Google sitemap / RSS **ping endpoint** | **Retired in 2023** | Not used. There is no replacement general Google URL-ping API. |
| Google **WebSub** (PubSubHubbub) | Still works as a **feed publish** signal | On the hour, `hub.mode=publish` is POSTed to `https://pubsubhubbub.appspot.com/` for `https://www.kavehrs.com/feed.xml`. The feed declares `<link rel="hub">` and `<link rel="self">`. This notifies WebSub subscribers of feed updates; it is **not** a per-URL Google indexing API. |
| Bing sitemap ping | **Retired** | Not used. |
| **IndexNow** (`api.indexnow.org`) | Active | Used for Bing and other IndexNow participants (e.g. Yandex, Seznam). Public key file: `/c8e4f0a1b2d39567e8f1a0c4b7d6e529.txt` (IndexNow keys are public by design; no GitHub secret required). |

**Bottom line for Google:** only the Atom feed WebSub publish runs. Individual article URLs are **not** POSTed to Google (no supported API). Discovery for Google still relies on crawl, sitemap, and feed subscription signals.

## Schedule (UTC)

| Cron | Mode | Action |
|---|---|---|
| `0 * * * *` | `feed` | Validate live `/feed.xml` → WebSub publish → IndexNow(`[feed.xml, sitemap.xml]`) |
| `30 * * * *` | `article` | IndexNow **one** published article URL |

`workflow_dispatch` allows `dry_run` (default `true`) and `mode` (`auto` / `feed` / `article`).

## Article rotation (stateless)

Published notes = every `_blog/*.{md,markdown}` with `layout != redirect`, not `published: false`, not `noindex: true`, sorted by `date` ascending (oldest first). Persian notes and climb reports in `_blog/` are included.

```
START = 2026-12-05T20:00:00Z   # fixed constant in search_pings.py
n     = whole hours since START
index = min(n, N - 1)
```

Hour 0 pings the oldest article; each later :30 slot advances one URL toward the newest; once the newest is reached, every later slot keeps pinging the newest. New published notes automatically become the new newest endpoint.

## Local commands

```bash
# Unit tests (no network)
cd .github/scripts && python3 -m unittest test_search_pings.py -v

# Dry-run feed / article modes
python3 .github/scripts/search_pings.py --mode feed --dry-run
python3 .github/scripts/search_pings.py --mode article --dry-run --now 2026-12-05T20:30:00Z

# After jekyll build: validate the generated Atom document
bundle exec jekyll build
python3 .github/scripts/search_pings.py --mode feed --dry-run --validate-feed _site/feed.xml
```

## Feed contract

`/feed.xml` must remain valid Atom XML with:

- `<link rel="self" href="https://www.kavehrs.com/feed.xml">`
- `<link rel="hub" href="https://pubsubhubbub.appspot.com/">`
- Up to 50 newest non-redirect `_blog/` entries (summaries only; full text stays on the page)
