# Health Optimizer

A single page with the core pillars of good health. Each pillar card has a short, evidence-based paragraph and a link to a separate tool that helps with that pillar. Below the cards, a numbered practical list turns the pillars into things to do.

**Use it:** open `index.html` in a browser. No install, no server, no build.

## Pillars

| Pillar | Basics | Tool |
|--------|--------|------|
| Sleep | 7+ hours, consistent wake time, light/dark, caffeine and alcohol timing ([research page](sleep.html)) | Not built yet |
| Exercise | 150 min moderate cardio + 2 days strength a week ([research page](exercise.html)) | Not built yet |
| Nutrition | Mostly whole, minimally processed foods ([research page](nutrition.html)) | [Whole Food First](https://toneyzhen.github.io/whole-food-first/) |

## Adding a pillar tool

1. Build the tool as its own project and repo (like Whole Food First).
2. In `index.html`, replace that pillar's `<span>… coming soon</span>` with an `<a href="…">` link.
3. Update the Tool column above.

## Pillar pages

Each pillar can have its own research page (`sleep.html`, `exercise.html`, `nutrition.html`), linked from its card with "Read the research →". Copy `sleep.html` to start a new one. Each page has:

- An evidence scale. Each badge grades the evidence for the claim in its section:
  - **Strong:** randomized trials show the effect, on health outcomes or on a well-established measure (blood pressure, cholesterol, measured sleep).
  - **Moderate:** large observational studies agree, but trials are missing, small, short or limited to a narrow group.
  - **Early:** few or small studies, or mixed results.
  - Guidelines and expert panels are cited for context but never raise a grade on their own.
- An "At a glance" list, one research section per recommendation with its evidence badge, and numbered references with DOI links.
- A "Last reviewed" date. Update it whenever you recheck the sources.

Check every citation against the paper itself (title, authors, year, and the claim). All pages share `style.css`.

## Adding a pillar

Copy one `<article class="pillar">` block in `index.html` and change its text. The grid shows 3 cards per row (2 on tablets, 1 on phones). Add any matching items to the practical list (`<section class="practical">`); its numbers update on their own.

## Design

Dark black-and-gold palette (near-black background, cream text, gold accent) with Inter and JetBrains Mono from Google Fonts, modeled on aleksgornik.com. Dark only; no light mode.

Content is general information, not medical advice. Each pillar card links its sources.
