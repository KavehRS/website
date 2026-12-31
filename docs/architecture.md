# Site architecture

Decided 2026-12-27. Jekyll and GitHub Pages stay; no framework change was needed.

## Before

- One flat list, `/notes/`, held everything: 226 American Alpine Journal translations, ski mountaineering translations, climb reports, and essays on society.
- No page explained what the site covers. `/projects/` was hidden from search engines and held placeholder text.
- Queued articles made up more than half of `_blog/` and belonged to the subject of another site, SKIMO.
- Two layouts repeated the same `<head>`. Blog pages carried two JSON-LD descriptions that disagreed about the author.
- Search on `/notes/` looked only at the newest season.

## Now

| Area | Page | What it holds |
|---|---|---|
| Personal identity | `/`, `/#about`, `/contact/` | Who Kaveh is, and the way into every other area |
| Knowledge and reference | `/knowledge/` | American Alpine Journal, ski mountaineering and avalanche safety, climb reports and rock climbing, training booklets |
| Personal perspectives | `/perspectives/` | Society and equality, life and experience |
| Projects | `/projects/` | Owned, independent, and external sites. A group for collaborations appears once `_data/projects.yml` has one |
| Notes | `/notes/` | Every note, newest first. Independent of the areas |

- **Notes do not move.** The area pages list notes; the notes keep their URL, date, and place in `/notes/`.
- **American Alpine Journal** belongs to Knowledge and reference. It is a large, sourced reference series, so the area page opens with it. The complete series stays in `/notes/` under its own filter.
- **Topics need no front matter.** `_includes/note-topic.html` reads tags and `translation_of`. Names live in `_data/topics.yml`.
- **Independent sites are external links** from `_data/projects.yml`.

## Files

| Purpose | Files |
|---|---|
| Data | `_data/navigation.yml`, `_data/topics.yml`, `_data/projects.yml` |
| Pages | `knowledge.md`, `perspectives.md`, `_pages/projects.md` |
| Lists | `_includes/{topic-notes,topic-cards,project-list,note-topic,crumbs}.html` |
| Metadata | `_includes/{head,hreflang,structured-data-logbook}.html` |
| Search | `_includes/hub-filter.html`, `assets/js/hub-filter.js` |

## Risks and checks

| Risk | Check |
|---|---|
| A published URL disappears | Compare the file list of two builds. Only the images of the moved notes may be missing |
| A note gets the wrong topic | Open the topic link on the note. Tags decide; personal notes with a mountaineering tag go in `personal_notes` |
| An article exists on both sites | `migrate-queue-to-skimo.py verify`, and `validate-editorial.py` in the skimo.info repo |
| Links to SKIMO break | Publish skimo.info first, then this site |
