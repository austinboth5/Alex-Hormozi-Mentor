# How to add new material

This page explains how the courses and YouTube videos were studied, so anyone can carry on from where it stopped. It is the "how". The rules for what may go into a skill are in [`CLAUDE.md`](../CLAUDE.md). Read that first.

The steps below worked on 2026-12-26. Websites change, so a step may need a small fix later.

## Before you start

1. Read `CLAUDE.md` (the rules), `SOURCES.md` (what has been read so far), and `CHANGELOG.md` (what changed lately).
2. Find the cut-off. `SOURCES.md` says the date of the newest YouTube video that was read, and lists what is not covered yet. Start from there.
3. Use legal, official sources only: his own free courses, his own channel and podcast, or books and files the repo owner has bought.

## Getting the words from a YouTube video

The skills are built from the captions (the written words of the video), not from watching it.

1. Install `yt-dlp`, a free tool that downloads captions. A clean way is inside a Python virtual environment (a private folder for Python tools):

   ```bash
   python3 -m venv ~/yt-venv
   ~/yt-venv/bin/pip install yt-dlp
   ```

2. List every video on the channel, newest first:

   ```bash
   ~/yt-venv/bin/yt-dlp --flat-playlist --print "%(id)s %(title)s" \
     "https://www.youtube.com/@AlexHormozi/videos"
   ```

3. Download the captions for one video, without the video itself:

   ```bash
   ~/yt-venv/bin/yt-dlp --skip-download --write-auto-subs --sub-langs en \
     --extractor-args "youtube:player_client=android_vr" \
     "https://youtu.be/VIDEO_ID"
   ```

   The `--extractor-args` line matters. Without it, YouTube answered with "page needs to be reloaded" and gave no captions.

4. Some videos have no captions, or will not load. Do not guess what they say. Write them down as gaps in `SOURCES.md`.

Captions are made by a machine, so names and some numbers come out wrong. Where his spoken sums do not add up, teach the method and leave the number out.

## Getting the words from a course lesson

Each free lesson page on acquisition.com/training has the full written transcript inside the page.

Page-reading tools often cut the transcript off at about the 10-minute mark. To get all of it, download the raw page and strip out the HTML tags (the page's layout code):

```bash
curl -sL "LESSON_PAGE_URL" -o lesson.html
python3 -c "import re,html,sys; t=open('lesson.html').read(); t=re.sub(r'(?s)<(script|style).*?</\1>','',t); print(html.unescape(re.sub(r'<[^>]+>',' ',t)))" > lesson.txt
```

Check that the text runs to the close of the lesson. If a page is empty or cut off, say so in `SOURCES.md`.

## Turning the words into skills

Think of it like a kitchen line: one person preps, one sorts, one cooks. With an AI tool that can run helper agents, the steps are:

1. **Read.** Each reader takes a small batch of transcripts (10 to 18 short videos, fewer if they are long) and writes notes in its own words. Each note is tagged with the skill it fits: offers, leads, sales, money, scale, team, founder, or mentor.
2. **Sort.** Bundle the notes by skill. For each skill, compare the notes with what the skill already teaches and keep only what is new. This step matters most for long videos, which repeat a lot.
3. **Write.** One writer per skill folds the new lessons into that skill: a new section in an existing part, or a new part file. It also adds the lookup rows in that skill's `SKILL.md`.
4. **Wrap up.** Update `SOURCES.md` (every video or lesson, the date read, how much was read, which skill it fed), then `README.md`, `CHANGELOG.md`, and `tests/routing-phrases.md`.

Notes and skills are always written in fresh words. Never paste or lightly reword the transcript.

## Before you commit

Follow the checklist in `CLAUDE.md`. Three things are easy to miss:

- Run `python3 scripts/build_bundles.py` after any change to a skill or to `VERSION`. It rebuilds the one-file copies in `dist/`.
- Run `python3 scripts/check_routing.py`. It must print OK.
- Open `.claude-plugin/plugin.json` and make sure it is not empty and its version matches `VERSION`.
