# Health Optimizer

A hub page and six research pages on the core pillars of good health, following the six pillars of lifestyle medicine (American College of Lifestyle Medicine). Each pillar card states its main target in one sentence and links to its research page and any available tool. Below the cards, a numbered practical list turns the pillars into things to do, in a suggested order balancing impact and practicality. Each list heading links directly to its supporting research section.

**Use it:** open `index.html` in a browser. No install, no server, no build.

## Pillars

| Pillar | Basics | Tool |
|--------|--------|------|
| Sleep | 7+ hours, consistent wake time, light/dark, caffeine and alcohol timing ([research page](sleep.html)) | [Sleep Schedule Planner](https://toneyzhen.github.io/sleep-schedule-planner/) |
| Exercise | 150 min moderate cardio + 2 days strength a week ([research page](exercise.html)) | [Strength Routine Generator](https://toneyzhen.github.io/strength-routine-generator/) |
| Nutrition | Mostly whole, minimally processed foods ([research page](nutrition.html)) | [Whole Food First](https://toneyzhen.github.io/whole-food-first/) |
| Stress | Exercise, sleep, mindfulness, slow breathing, time outdoors, when to get help ([research page](stress.html)) | Coming soon |
| Social connection | Regular contact, friendships, helping others, loneliness ([research page](social.html)) | [People](https://people-crm-phi.vercel.app/) |
| Risky substances | Quit smoking, don't start vaping, drink less, cannabis, naloxone ([research page](substances.html)) | Coming soon |

## Adding a pillar tool

1. Build the tool as its own project and repo (like Whole Food First).
2. In `index.html`, replace that pillar's `<span>Tool coming soon</span>` with an `<a href="…">` link.
3. Update the Tool column above.

## Pillar pages

Each pillar has its own research page (`sleep.html`, `exercise.html`, `nutrition.html`, `stress.html`, `social.html`, `substances.html`), linked from its card with "Read the research →". Copy `sleep.html` to start a new one. Each page has:

- Evidence tags under each section heading (`<p class="evidence">`): Guideline, Trials, Lab studies or Observational, one for each kind of source the section cites. A key above the first section (`<ul class="legend">`) explains the tags that page uses. The text still says in plain words how strong each study is.
- An "At a glance" list, one research section per recommendation, and numbered references with DOI links.
- Summary lists and research sections follow the same suggested practical order. This is an editorial starting point; individual priorities can differ.
- Each research section leads with a "What to do" takeaway, followed by the evidence. Use `<strong class="target">` to highlight actionable targets in lists and takeaways; study statistics keep the normal body styling.
- A "Last reviewed" date. Update it whenever you recheck the sources.

Check every citation against the paper itself (title, authors, year, and the claim). All pages share `style.css`.

Before pushing, run `python check.py` (add `--doi` to also confirm every DOI exists). GitHub also runs it on every push (`.github/workflows/check.yml`) and marks the commit with a red X if it fails. It flags links to missing files or sections, duplicate ids, and citation numbers that are out of order or point to the wrong reference.

The pillar pages also load `anchors.js` to align initial research links after web fonts settle, while preserving manual scrolling and history restoration.

## Adding a pillar

Copy one `<article class="pillar">` block in `index.html` and change its text. The grid shows 3 cards per row (2 on tablets, 1 on phones). Add any matching items to the practical list (`<section class="block" id="practical">`); its numbers update on their own. If the pillar gets a research page, add its link to the top bar (`<nav class="topnav">`) in every page. On phones the top bar shows the links in two rows of three and scrolls away with the page, so keep it to six links or adjust the grid in `style.css`.

## Design

Dark black-and-gold palette (near-black background, cream text, gold accent) with Inter and JetBrains Mono from Google Fonts, modeled on aleksgornik.com. Dark only; no light mode.

Gold accents the homepage heading and pillar titles, and emphasizes actionable targets and their takeaway panels. Links use underlines, active navigation is underlined, and list numbers, takeaway labels, and unavailable tools use muted colors.

This is a personal project sharing general health information, not medical advice. Each pillar card links its sources.
