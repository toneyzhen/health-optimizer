# Health Optimizer

A single page with the core pillars of good health. Each pillar has short, evidence-based basics and a link to a separate tool that helps with that pillar.

**Use it:** open `index.html` in a browser. No install, no server, no build.

## Pillars

| Pillar | Basics | Tool |
|--------|--------|------|
| Sleep | 7+ hours, consistent wake time, light/dark, caffeine and alcohol timing | Not built yet |
| Exercise | 150 min moderate cardio + 2 days strength a week | Not built yet |
| Nutrition | Mostly whole, minimally processed foods | [Whole Food First](https://toneyzhen.github.io/whole-food-first/) |

## Adding a pillar tool

1. Build the tool as its own project and repo (like Whole Food First).
2. In `index.html`, replace that pillar's `<span>… coming soon</span>` with an `<a href="…">` link.
3. Update the Tool column above.

## Adding a pillar

Copy one `<article class="pillar">` block in `index.html` and change its text. The grid adds the column on its own.

## Design

Uses the same color palette as Whole Food First, with light and dark mode following the system setting.

Content is general information, not medical advice. Each pillar card links its sources.
