---
name: da-captions-kit
description: Make the subtitles (English and Hindi), the chapters, the publishing guide and the upload-kit zip for a finished Decision Altitude episode. Use when the creator asks for captions, subtitles, chapters, a publish kit, a publishing guide, Hindi texts or an upload kit, after the long video and its mix are final.
---

# Decision Altitude: captions, chapters and the publish kit

Worked example: episode 05. Captions in `episodes/05-ba-5390/edit/`, the guide in `episodes/05-ba-5390/publish/`,
the kit at `E:\Arpan_yt_extra\Decision Altitude\ep05_upload_kit.zip`. Publishing itself is the `da-publish` skill;
titles and thumbnails follow `docs/production_playbook.md` ("Thumbnails and titles", §7).

## What is settled (do not ask again)

- **Subtitles come from the script and the narration timeline, not from speech recognition.** Text is the spoken
  script in written form (digits restored: "five three nine zero" → "5390"). At most 2 lines of 42 characters
  (Hindi: about 40 visible characters, combining marks not counted), cues 1 to 6 s, never overlapping.
- **Hindi subtitles use the fitted dub's times** (`voice/fit_hi_v2.csv`), which are film times. Text breaks only at a
  space, so a conjunct or matra is never split.
- **Chapters come from the edl** (`edit/edl.json` → `chapters`), rounded down to whole seconds, the first at 0:00.
- **Every text the creator pastes lives in the guide**, in one "copy-paste texts" section. Nothing is invented at
  upload time. Shorts titles and descriptions live in `shorts/shorts.md`.
- **Titles lead with the danger or the event a stranger searches for, then the twist.**
- **Always in the kit:** "Altered or synthetic content = Yes", the reconstruction line, the source line, the photo
  credits, `Music by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au`, and an honest "still open" list.
- **Cadence (as in `da-publish`):** one story runs 7 to 8 days from the long video's launch. Shorts every other day
  inside that window, the community poll on a day with no Short, each Reel with its Short. Vary the slots (Nepal
  time 13:15, 01:15, 22:45; 21:45 is the baseline for the long video and the first Short) and log each in `analytics.md`.
- **The zip and the media are never committed.** Scripts, `.srt` files and the guide are.

## Inputs

| What | Ep05 path |
| --- | --- |
| Narration parts and times (EN) | `voice/lines_en_parts.txt`, `voice/timeline_en_v1.parts.csv` |
| Hindi lines and fit | `voice/lines_hi.txt`, `voice/fit_hi_v2.csv` |
| Shots, chapters, end screen | `edit/edl.json` (`programmeEnd` 866.7; end screen 846.7 to 866.7 s) |
| Final video and Hindi track | `edit/final/ep05_ba5390_final_1080.mp4`, `edit/final/ep05_ba5390_hi_audio.m4a` |
| Thumbnails | `visuals/thumbs/Thumb05-*.jpg` (and `*-HI.jpg`) |
| Shorts | `visuals/renders/shorts/*.mp4`, `shorts/shorts.md` |
| Sources and credits | `sources.md` |

Python: `E:\Arpan_yt_std\tools\third_party\voice_env\Scripts\python.exe -I`. All laptop work, seconds to run.

## Order of work

1. **English subtitles:** `python -I edit/build_captions.py` → `edit/captions_en.srt` (ep05: 212 cues). Add the
   episode's spoken→written pairs to `WRITTEN` at the top of the script.
2. **Hindi subtitles:** `python -I edit/build_captions_hi.py` → `edit/captions_hi.srt`.
3. **Chapters:** read `chapters` from the edl, round down, write them into the description. Check against the film:
   each chapter title names what starts there, in the viewer's words.
4. **Publishing guide** (`publish/PUBLISHING_GUIDE.md`), same shape as ep05's:
   1 Pre-flight (files with absolute paths, sizes, loudness; rights and disclosure tick-list; monetisation) ·
   2 YouTube in Studio (upload and details, subtitles, launch hour, community posts) · 3 Other platforms ·
   4 First 48 hours and first week (do / don't touch) · 5 Test plan (thumbnails, what to read) ·
   6 Copy-paste texts (title, description with chapters and credits, tags, pinned comment, Facebook, Instagram,
   short posts) · 7 Notes the guide relies on · 8 Shorts (schedule, per-upload settings, what to measure).
5. **Hindi texts** (`publish/HINDI_TEXTS.md`): Hindi title and description, the Studio steps to add the language,
   the audio track and the subtitles. Hindi thumbnails are the same pictures with Hindi words (`Thumb05-D1-HI`,
   `Thumb05-E1-HI` in `remotion/src/Ep05/compositions.tsx`; Noto Sans Devanagari Black, no letter-spacing).
6. **`publish/analytics.md`:** empty table, one row per item (slot, link, 48 h and day 7 numbers).
7. **Upload kit zip**, built in a scratch folder and zipped to the desktop project folder (not the repo):

   ```
   epNN_upload_kit/
     README_START_HERE.txt        what each folder is, upload order, "still open" list
     1_long_video/                final 1080p mp4, captions_en.srt
     2_thumbnails/                test_A_<name>.jpg, test_B_<name>.jpg, other_options/
     3_shorts/                    the Shorts, current versions only, named by order
     4_publish_kit/               PUBLISHING_GUIDE.md, SHORTS_titles_descriptions.md (copy of shorts.md)
     5_hindi/                     hi audio .m4a, captions_hi.srt, HINDI_TEXTS.md, Hindi thumbnails
   ```

   `Compress-Archive -Path <scratch>\epNN_upload_kit -DestinationPath "E:\Arpan_yt_extra\Decision Altitude\epNN_upload_kit.zip" -Force`
   (works under 2 GB; ep05 is 0.83 GB).

## Checks before handing over

- Open each `.srt`: cue count, first and last time, last cue ends before the end screen, no cue over 2 lines.
- Spot-check five cues against the timeline at the start, middle and end; Hindi the same against the fit file.
- Every number in the guide (duration, LUFS, peak, file size) was measured on the file named, with the date.
- Every path in the guide exists; every Short in the kit is the current cut (a `_v2` replaces the plain file:
  compare durations with `shorts.md`), renamed without the suffix inside the zip.
- List the zip's entries after building and compare with the README.
- `LONG_VIDEO_URL` placeholders are marked for `da-publish` to fill.
- The "still open" list is honest: what nobody has watched, heard or read, and every unconfirmed licence.

## What went wrong before (check for it)

- The guide still said "No Hindi track" after the track existed: re-read the guide whenever a new file lands.
- An older cut of a Short was still in the renders folder next to the new one, and was picked up at upload.
- The kit's guide copy went stale after the repo guide changed: rebuild the zip, or say in the README which is newer.
- The Shorts schedule was first "every third day"; the creator set every other day inside 7 to 8 days.
- Hindi line s04 (the co-pilot's age) was misheard by the automatic check on every take: it needs a human ear.
- A title that only made sense to someone who knew the story had to be rewritten before scheduling.

## Ask the creator when

- The launch date, the thumbnail pair for the test, or a title is not yet their decision.
- A Hindi title or line changes meaning to fit (give both wordings).
- A licence in the tick-list cannot be confirmed from its source page.
