# Health Optimizer

A hub page and six research pages on the core pillars of good health, following the six pillars of lifestyle medicine (American College of Lifestyle Medicine). Each pillar card states its main target in one sentence and links to its research page and any available tool. Below the cards, "Where to start" lists one-line things to do as numbered chips, in a suggested order, each linking to its research section.

**Use it:** open `index.html` in a browser. No install, no server, no build.

## Pillars

| Pillar | Basics | Tool |
|--------|--------|------|
| Sleep | 7+ hours, consistent wake time, light/dark, caffeine and alcohol timing ([research page](sleep.html)) | [Sleep Schedule Planner](https://toneyzhen.github.io/sleep-schedule-planner/) |
| Exercise | 150 min moderate cardio + 2 days strength a week ([research page](exercise.html)) | [Strength Routine Generator](https://toneyzhen.github.io/strength-routine-generator/) |
| Nutrition | Mostly whole, minimally processed foods ([research page](nutrition.html)) | [Whole Food First](https://toneyzhen.github.io/whole-food-first/) |
| Stress | Exercise, sleep, mindfulness, slow breathing, time outdoors, when to get help ([research page](stress.html)) | Breathing timer, built into the home page card (4 s in, 6 s out) |
| Social connection | Regular contact, friendships, helping others, loneliness ([research page](social.html)) | — |
| Risky substances | Quit smoking, don't start vaping, drink less, cannabis, naloxone ([research page](substances.html)) | — |

## Adding a pillar tool

1. Build the tool as its own project and repo (like Whole Food First).
2. In `index.html`, add `<p class="tool"><a href="…">…</a></p>` to that pillar's card, after "Read the research".
3. Update the Tool column above.

## Pillar pages

Each pillar has its own research page (`sleep.html`, `exercise.html`, `nutrition.html`, `stress.html`, `social.html`, `substances.html`), linked from its card with "Read the research →". Copy `sleep.html` to start a new one. Each page has:

- Evidence tags under each section heading (`<p class="evidence">`): Guideline, Trials, Lab studies or Observational, one for each kind of source the section cites. A key above the first section (`<ul class="legend">`) explains the tags that page uses. Below the tags, "Words used on this page" defines study terms the page uses (meta-analysis, odds and so on); a rare term gets a short grey definition (`<span class="def">`) where it first appears. The text still says in plain words how strong each study is.
- An "At a glance" list, one research section per recommendation, and numbered references with DOI links.
- Summary lists and research sections follow the same suggested practical order. This is an editorial starting point; individual priorities can differ.
- Each research section leads with a "What to do" takeaway, followed by the evidence. Use `<strong class="target">` to highlight actionable targets in lists and takeaways; study statistics keep the normal body styling.
- A "Last reviewed" date. Update it whenever you recheck the sources.

Check every citation against the paper itself (title, authors, year, and the claim). All pages share `style.css`.

Before pushing, run `python check.py` (add `--doi` to also confirm every DOI and outside link works). GitHub also runs it on every push (`.github/workflows/check.yml`) and marks the commit with a red X if it fails. It flags links to missing files or sections, duplicate ids, and citation numbers that are out of order or point to the wrong reference. It also warns when a page's "Last reviewed" date is more than 12 months old. Pages load `style.css`, `nav.js` and `anchors.js` with a `?v=` version so visitors never get new HTML with an old cached file; after editing any of those, run `python check.py --stamp` (the check fails until you do). GitHub also runs `node timer.test.js`, which tests the breathing timer.

The pillar pages also load `anchors.js` to align initial research links after web fonts settle, while preserving manual scrolling and history restoration.

## Adding a pillar

Copy one `<article class="pillar pillar-…">` block in `index.html` and change its text. Give the pillar a color line (`.pillar-<name>` in `style.css`) and an icon (`<symbol id="<name>">` in `icons.svg`), and put the `pillar-<name>` class on its card, its chips and its research page's `<body>`. The grid shows all 6 cards in one row on screens 1200px and wider, 3 per row below that (2 on tablets, 1 on phones). If the pillar gets a research page, add its link to the top bar (`<nav class="topnav">`) in every page. On phones the top bar stays pinned and shows a **Menu** button that opens the links (`nav.js`; without JavaScript the links wrap under the brand). `404.html` is the page GitHub Pages shows for a missing address; its nav is copied from `index.html`, so update it too.

## Design

Dark black-and-gold palette (near-black background, cream text, gold accent). Each pillar swaps the accent for its own color (`.pillar-sleep` and so on in `style.css`) and has a line icon from `icons.svg`. Fonts are Inter and JetBrains Mono (Latin subset, from Google Fonts), served from `fonts/` with their SIL Open Font License files so no other server slows the first paint. Modeled on aleksgornik.com. Dark only; no light mode. The share image (`og-image.png`) is a screenshot of `src/og-image.html`; the command to rebuild it is at the top of that file.

Gold accents the homepage heading and the Risky substances pillar. Each pillar's color marks its card title, targets, chip numbers, and its research page's takeaway panels and current nav link. Links use underlines; list numbers and takeaway labels use muted colors.

This is a personal project sharing general health information, not medical advice. Each research page lists its sources.
