# Family cookbook

156 family recipes transcribed from handwritten and printed recipe cards, with instant search, scaling, cook mode and several looks (classic, dark, index card, vintage card, clean cards).

Steps, amounts and times that were not on the original card are tagged **added** in the site.

- `index.html` — the site
- `recipes.json` — the recipe data

Live site: https://dsogh.github.io/recipes/

## How updates work

`build/` holds the cleanup: `data/rows.json` (every card read in the Recipe box), `build_data.py` + `fill.py` (the edits and filled-in steps), `additions.py` (cards added later) and `page.html` (the site template). `build/deploy.sh` rebuilds the site into the repo root. A daily scheduled check adds any new Recipe box cards and pushes the update; the live page notices the new version and reloads.
