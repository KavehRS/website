#!/usr/bin/env python3
"""Move scheduled, not yet published notes from _blog/ to the Persian edition of skimo.info.

    python3 .cursor/scripts/migrate-queue-to-skimo.py inventory
    python3 .cursor/scripts/migrate-queue-to-skimo.py migrate --skimo ../skimo.info
    python3 .cursor/scripts/migrate-queue-to-skimo.py verify  --skimo ../skimo.info
    python3 .cursor/scripts/migrate-queue-to-skimo.py prune   --skimo ../skimo.info

"Scheduled" means a date after --cutoff (default: now), the same test Jekyll applies
with future: false. The source is only deleted by "prune", and only for items that
pass verification. Source files are read from --source-ref (a git commit), so
"verify" still works after "prune" and the commit doubles as the backup.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import re
import shutil
import subprocess
import sys
import urllib.parse
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "docs/migrations/2026-12-skimo-fa"
KAVEHRS = "https://www.kavehrs.com"
SKIMO = "https://skimo.info"
AUTHOR_ID = "kaveh-rezaei-shiraz"

# The caption and alt text kavehrs.com used for this photo describe two people climbing.
# It shows one skier descending; skimo.info already carries the corrected description.
IMAGES_WITH_WRONG_DESCRIPTION = {"alpine-skimo-hero"}

# Links that never worked on kavehrs.com, and the page they meant.
BROKEN_LINKS = {
    "2026-12-05-essential-ski-mountaineering-equipment": f"{SKIMO}/blog/essential-ski-mountaineering-equipment/",
}

LINK_RE = re.compile(r'(?<=[("])/blog/(\d{4}-\d{2}-\d{2}-[a-z0-9-]+)/?(?=[)"#])')


def git(*args: str, binary: bool = False):
    result = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, check=True)
    return result.stdout if binary else result.stdout.decode("utf-8")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def split_front_matter(text: str) -> tuple[dict, str]:
    match = re.match(r"---\n(.*?)\n---[ \t]*\n", text, re.S)
    if not match:
        raise ValueError("no front matter")
    return yaml.safe_load(match.group(1)), text[match.end():]


def as_utc(value) -> dt.datetime:
    if isinstance(value, dt.datetime):
        return value.replace(tzinfo=dt.timezone.utc) if value.tzinfo is None else value.astimezone(dt.timezone.utc)
    if isinstance(value, dt.date):
        return dt.datetime(value.year, value.month, value.day, tzinfo=dt.timezone.utc)
    return dt.datetime.fromisoformat(str(value).replace(" +0000", "+00:00")).astimezone(dt.timezone.utc)


class Source:
    """Every _blog document at one commit, split into published and scheduled."""

    def __init__(self, ref: str, cutoff: dt.datetime):
        self.ref = git("rev-parse", ref).strip()
        self.cutoff = cutoff
        self.docs: dict[str, dict] = {}
        for path in git("ls-tree", "-r", "--name-only", self.ref, "_blog").split():
            if not path.endswith((".md", ".markdown")):
                continue
            raw = git("show", f"{self.ref}:{path}", binary=True)
            text = raw.decode("utf-8")
            data, body = split_front_matter(text)
            raw_date = re.search(r"^date:\s*(.+?)\s*$", text, re.M).group(1)
            self.docs[Path(path).stem] = {
                "path": path, "data": data, "body": body, "raw_date": raw_date,
                "sha256": sha(raw), "status": self.classify(data),
            }

    def classify(self, data: dict) -> str:
        if data.get("published") is False or data.get("draft") is True:
            return "draft"
        if data.get("layout") == "redirect":
            return "redirect"
        if not data.get("date"):
            return "ambiguous"
        if as_utc(data["date"]) <= self.cutoff:
            return "published"
        # Only translations of skimo.info articles have an owner on the other site.
        origin = data.get("translation_of")
        if isinstance(origin, dict) and str(origin.get("url", "")).startswith(f"{SKIMO}/blog/"):
            return "scheduled"
        return "ambiguous"

    def scheduled(self) -> dict[str, dict]:
        return {stem: doc for stem, doc in self.docs.items() if doc["status"] == "scheduled"}


class Destination:
    def __init__(self, root: Path):
        self.root = root
        self.images = {i["id"]: i for i in yaml.safe_load((root / "_data/images.yml").read_text("utf-8"))}
        self.labels = yaml.safe_load((root / "_data/tag_labels/fa.yml").read_text("utf-8"))
        self.label_to_slug: dict[str, str] = {}
        for slug, label in self.labels.items():
            self.label_to_slug.setdefault(label, slug)
        self.english = {}
        for path in sorted((root / "_posts/en").glob("*.md")):
            data, _ = split_front_matter(path.read_text("utf-8"))
            self.english[path.stem[11:]] = data


def quoted(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def convert(stem: str, source: Source, dest: Destination, reviewed: str) -> tuple[str, dict]:
    doc = source.docs[stem]
    data = doc["data"]
    slug = stem[11:]
    english = dest.english[slug]
    queued = source.scheduled()
    notes: list[str] = []

    if data["translation_of"]["url"] != f"{SKIMO}/blog/{slug}/":
        raise ValueError(f"{stem}: translation_of does not match its slug")
    if as_utc(data["date"]) != as_utc(english["date"]):
        raise ValueError(f"{stem}: date differs from the English article")
    image_id = Path(data["image"]["path"]).stem
    if image_id not in dest.images or image_id != english.get("hero_image_id"):
        raise ValueError(f"{stem}: image {image_id} is not the hero image on skimo.info")
    caption = urllib.parse.unquote(data["image"]["caption"])
    if urllib.parse.unquote(dest.images[image_id]["source_url"]) not in caption:
        raise ValueError(f"{stem}: image credit differs from skimo.info")

    counts = {"to_fa": 0, "to_kavehrs": 0, "repaired": 0}

    def target(old: str) -> str:
        if old in queued:
            counts["to_fa"] += 1
            return f"/fa/blog/{old[11:]}/"
        if old in BROKEN_LINKS:
            counts["repaired"] += 1
            return BROKEN_LINKS[old]
        if source.docs.get(old, {}).get("status") == "published":
            counts["to_kavehrs"] += 1
            return f"{KAVEHRS}/blog/{old}/"
        raise ValueError(f"{stem}: link to unknown note {old}")

    body = LINK_RE.sub(lambda m: target(m.group(1)), doc["body"])
    if re.search(r'[("]/blog/', body):
        raise ValueError(f"{stem}: unconverted internal link")

    tags = []
    for tag in data["tags"]:
        name = "mountaineering" if tag == "Mountaineering" else dest.label_to_slug.get(tag, tag)
        if name not in tags:
            tags.append(name)

    related_ids, related_links = [], []
    for item in data.get("related") or []:
        old = item["url"].strip("/").split("/")[-1]
        if old in queued:
            related_ids.append(dest.english[old[11:]]["content_id"].replace("article-en-", "article-fa-", 1))
        else:
            related_links.append((item["title"], target(old)))

    review_status = data.get("expert_review_status")
    if not review_status and english.get("expert_review_status"):
        review_status = english["expert_review_status"]
        notes.append("expert_review_status added from the English article")

    out = [
        "---",
        f"content_id: {english['content_id'].replace('article-en-', 'article-fa-', 1)}",
        "lang: fa",
        "content_type: article",
        "status: published",
        "published: true",
        f"language_reviewed: {reviewed}",
        f"translation_id: {english['translation_id']}",
        f"title: {quoted(data['title'])}",
        f"description: {quoted(data['description'])}",
        f"date: {doc['raw_date']}",
        f"last_modified_at: '{doc['raw_date'][:10]}'",
        f"author: {english['author']}",
        f"translator: {AUTHOR_ID}",
        "translation_of:",
        f"  url: {quoted(data['translation_of']['url'])}",
        f"  lang: {data['translation_of']['lang']}",
        f"  title: {quoted(data['translation_of']['title'])}",
    ]
    if review_status:
        out.append(f"expert_review_status: {review_status}")
    out.append(f"category: {english['category']}")
    out.append("tags:")
    out += [f"- {tag if re.fullmatch('[a-z0-9-]+', tag) else quoted(tag)}" for tag in tags]
    if related_ids:
        out.append("related_ids:")
        out += [f"- {rid}" for rid in related_ids]
    if related_links:
        out.append("related_links:")
        for title, url in related_links:
            out += [f"- title: {quoted(title)}", f"  url: {url}"]
    out.append(f"hero_image_id: {image_id}")
    if image_id in IMAGES_WITH_WRONG_DESCRIPTION:
        notes.append("image alt and caption: skimo.info's corrected text used")
    else:
        out.append(f"image_alt: {quoted(data['image']['alt'])}")
        out.append(f"image_caption: {quoted(data['image']['caption'])}")
    out.append("---\n")
    if counts["repaired"]:
        notes.append("link to a note that never existed now points to the English article")
    return "\n".join(out) + body, {**counts, "notes": notes, "image_id": image_id, "category": english["category"]}


def check(stem: str, source: Source, dest: Destination) -> list[str]:
    """Compare a migrated file with its source. An empty list means it passed."""
    doc, data, slug = source.docs[stem], source.docs[stem]["data"], stem[11:]
    path = dest.root / "_posts/fa" / f"{stem}.md"
    if not path.is_file():
        return ["missing in destination"]
    new, body = split_front_matter(path.read_text("utf-8"))
    problems = []

    by_slug = {old[11:]: old for old in source.scheduled()}
    restored = re.sub(r"(?<=[(\"])/fa/blog/([a-z0-9-]+)/", lambda m: f"/blog/{by_slug[m.group(1)]}/", body)
    restored = re.sub(rf"(?<=[(\"]){re.escape(KAVEHRS)}/blog/", "/blog/", restored)
    for old, url in BROKEN_LINKS.items():
        if f"/blog/{old}/" in doc["body"]:
            restored = restored.replace(url, f"/blog/{old}/")
    if restored != doc["body"]:
        problems.append("body text differs")

    for key in ("title", "description"):
        if new[key] != data[key]:
            problems.append(f"{key} differs")
    if as_utc(new["date"]) != as_utc(data["date"]):
        problems.append("date differs")
    if any(new["translation_of"][k] != data["translation_of"][k] for k in ("url", "lang", "title")):
        problems.append("attribution differs")
    if new.get("translator") != AUTHOR_ID:
        problems.append("translator missing")
    shown = [dest.labels.get(tag, tag) for tag in new["tags"]]
    wanted = [dest.labels["mountaineering"] if tag == "Mountaineering" else tag for tag in data["tags"]]
    if shown != list(dict.fromkeys(wanted)):
        problems.append("tags differ")
    if len(new.get("related_ids") or []) + len(new.get("related_links") or []) != len(data.get("related") or []):
        problems.append("related links differ")
    if data.get("expert_review_status") and new.get("expert_review_status") != data["expert_review_status"]:
        problems.append("review flag lost")
    image = dest.images.get(new["hero_image_id"])
    if not image or not all((dest.root / image[k].lstrip("/")).is_file() for k in ("src", "src_small")):
        problems.append("image missing")
    elif new["hero_image_id"] not in IMAGES_WITH_WRONG_DESCRIPTION and (
        new.get("image_alt") != data["image"]["alt"] or new.get("image_caption") != data["image"]["caption"]
    ):
        problems.append("image text differs")
    if slug != path.stem[11:]:
        problems.append("slug differs")
    return problems


def remove_companions(dest: Destination, stems: list[str]) -> int:
    """The on-site Persian article supplies hreflang=fa, so its off-site entry goes."""
    path = dest.root / "_data/persian_companions.yml"
    urls = {f"{KAVEHRS}/blog/{stem}/" for stem in stems}
    blocks = re.split(r"(?m)(?=^[a-z0-9][^\n:]*:\n)", path.read_text("utf-8"))
    kept = [b for b in blocks if not any(f'"{url}"' in b for url in urls)]
    path.write_text("".join(kept).rstrip("\n") + "\n", "utf-8")
    return len(blocks) - len(kept)


def write_inventory(source: Source) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "inventory.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["source_path", "status", "date", "url_path", "title"])
        for stem, doc in sorted(source.docs.items()):
            writer.writerow([doc["path"], doc["status"], doc["raw_date"], f"/blog/{stem}/", doc["data"].get("title", "")])


def write_manifest(source: Source, dest: Destination, info: dict[str, dict], results: dict[str, list[str]], pruned: bool) -> None:
    with (OUT / "manifest.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow([
            "original_filename", "original_path", "original_publication_date", "destination_path", "destination_url",
            "migration_status", "validation_result", "original_sha256", "destination_sha256", "original_image",
            "destination_image_id", "category", "links_to_skimo_fa", "links_to_kavehrs", "links_repaired", "notes",
        ])
        for stem in sorted(info):
            doc, row = source.docs[stem], info[stem]
            path = dest.root / "_posts/fa" / f"{stem}.md"
            problems = results[stem]
            gone = not (ROOT / doc["path"]).exists()
            state = "failed" if problems else "migrated, removed from source" if pruned and gone else "migrated, source kept"
            writer.writerow([
                f"{stem}.md", doc["path"], doc["raw_date"], f"_posts/fa/{stem}.md", f"{SKIMO}/fa/blog/{stem[11:]}/",
                state, "; ".join(problems) or "passed", doc["sha256"], sha(path.read_bytes()) if path.is_file() else "",
                doc["data"]["image"]["path"], row["image_id"], row["category"], row["to_fa"], row["to_kavehrs"],
                row["repaired"], "; ".join(row["notes"]),
            ])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["inventory", "migrate", "verify", "prune"])
    parser.add_argument("--skimo", type=Path, default=ROOT.parent / "skimo.info")
    parser.add_argument("--source-ref", default="HEAD")
    parser.add_argument("--cutoff", help="ISO time; notes dated later count as scheduled (default: now)")
    args = parser.parse_args()
    cutoff = as_utc(args.cutoff) if args.cutoff else dt.datetime.now(dt.timezone.utc)

    source = Source(args.source_ref, cutoff)
    totals: dict[str, int] = {}
    for doc in source.docs.values():
        totals[doc["status"]] = totals.get(doc["status"], 0) + 1
    print(f"source {source.ref[:7]}, cutoff {cutoff:%Y-%m-%d %H:%M} UTC: {totals}")
    if args.command == "inventory":
        write_inventory(source)
        return 0

    dest = Destination(args.skimo.resolve())
    stems = sorted(source.scheduled())
    info = {}
    for stem in stems:
        reviewed = git("log", "-1", "--format=%cs", source.ref, "--", source.docs[stem]["path"]).strip()
        text, info[stem] = convert(stem, source, dest, reviewed)
        if args.command == "migrate":
            path = dest.root / "_posts/fa" / f"{stem}.md"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, "utf-8")
    if args.command == "migrate":
        write_inventory(source)
        print(f"companion entries removed: {remove_companions(dest, stems)}")

    results = {stem: check(stem, source, dest) for stem in stems}
    failed = {stem: p for stem, p in results.items() if p}
    if args.command == "prune":
        for stem in stems:
            if stem in failed:
                continue
            (ROOT / source.docs[stem]["path"]).unlink(missing_ok=True)
            shutil.rmtree(ROOT / "assets/blog" / stem, ignore_errors=True)
    write_manifest(source, dest, info, results, pruned=args.command in ("prune", "verify"))
    print(f"{len(stems) - len(failed)} passed, {len(failed)} failed")
    for stem, problems in list(failed.items())[:20]:
        print(f"  {stem}: {', '.join(problems)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
