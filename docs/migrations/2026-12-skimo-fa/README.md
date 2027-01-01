# Queued Persian translations: move to the Persian journal of SKIMO

Date: 2026-12-31. Source: `KavehRS/website`, commit `078ac1c`. Destination: `Alpinschool/skimo.info`, `_posts/fa/`.

| | |
|---|---|
| Notes in `_blog/` before the move | 621 |
| Already published, not touched | 287 |
| Scheduled, moved | 334 (2027-01-01 to 2027-11-30, one per day) |
| Scheduled, not moved | 0 |
| Unclear cases | 0 |

- `inventory.csv`: every scheduled note as found in the source.
- `length-mismatches.csv`: pairs whose Persian and English texts differ a lot in length.
- `manifest.csv`: source file, destination file and URL, date, status, validation result, checksums, and notes for each item.

Cut-off: a note counted as scheduled when its `date` was later than the time of the run. Undated drafts in `_drafts/` are not scheduled and stay here.

## What stayed the same

Body text, title, description, publication date and time, tags, translator, and photo credit. `verify` compares each destination file with its source in Git and fails on any difference that the list below does not cover.

## What changed in each file

| Source | Destination | Reason |
|---|---|---|
| `_blog/<date>-<slug>.md` | `_posts/fa/<date>-<slug>.md` | Layout of that repo |
| `/blog/<date>-<slug>/` | `/fa/blog/<slug>/` | URL pattern of its other journals |
| `alternates` | `translation_id` | Templates there build `hreflang` from it |
| `related` | `related_ids`, `related_links` | Items on SKIMO, and items that stay on kavehrs.com |
| `image` and a copy of the file | `hero_image_id` | The same photo already exists there with its licence record |
| Links between queued notes | `/fa/blog/<slug>/` | Their new address |
| Links to published notes | `https://www.kavehrs.com/blog/…` | They stay here |
| `layout`, `dir_attr` | removed | Set by the defaults there |
| (none) | `category`, `author` | Taken from the English version |

Exceptions, marked in the `notes` column of the manifest:

- 32 items gained `expert_review_status: pending_external_review`, because their English version carries it.
- 21 items use the corrected description of the photo `alpine-skimo-hero`, which shows one skier and not two climbers.
- 1 link pointed to a note that never existed. It now points to the correct one.

## Published notes here

No published note changed. The four translations dated 2026-12-28 to 2026-12-31 went live here before the move, so they stay here and SKIMO links to them. No redirect was added: none of the moved notes had been published here.

## Known limitation: Persian and English versions differ in length

Word counts of each Persian text and the English text it names as its source: 59 pairs are similar in length (ratio 0.6 to 1.6), 110 Persian texts are much shorter (mostly February to May 2027), and 165 are much longer (mostly July to November 2027). The texts were moved as they are and keep their schedule (owner decision, 2026-12-31). The page therefore says "English version of this article" and not "translation of this article". `length-mismatches.csv` lists the 275 pairs in order of publication, for an editor to compare. A length difference is a sign to check a pair, not proof of an error.

## Run again or restore

```bash
# Check every destination file against its source in Git
python3 .cursor/scripts/migrate-queue-to-skimo.py verify --skimo ../skimo.info --source-ref 078ac1c

# Restore the queue here (then delete _posts/fa/ in the other repo)
git checkout 078ac1c -- _blog assets/blog
```

If the live site publishes a queued note before this change is pushed, restore that note here and remove it from `_posts/fa/`: published notes stay on kavehrs.com.
