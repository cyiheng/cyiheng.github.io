# 02_build — render the static website

## Purpose

Turn the approved data and the hand-written templates/styles into plain HTML that GitHub Pages can serve with no backend or runtime framework.

## Inputs

- `../../data/profile.json`
- `../../data/publications.json`
- `../../data/projects.json`
- `../../data/teaching.json`
- `../../templates/base.html` and page templates
- `../../scripts/build.py`
- `../../assets/css/style.css`
- `../../assets/js/site.js`
- `../../assets/images/og-card.png`
- `../../assets/icons/favicon.svg`

## Process

1. Run `python scripts/build.py`.
2. The script loads and validates the JSON shape, composition rules, and publication counts.
3. It fills the page templates, writes the page set (Home, About, Research, Publications, Teaching, CV, Contact, 404), builds the sitemap and robots file, and ensures `.nojekyll`.
4. It can write only the deployable files to `dist/` with `--output dist`; source docs and templates are not copied.
5. Node/JS is not used to render content. `assets/js/site.js` is progressive enhancement (theme and mobile navigation) only.

## Outputs

- `../../index.html`
- `../../pages/{about,research,publications,teaching,cv,contact}.html`
- `../../404.html`
- `../../sitemap.xml`
- `../../robots.txt`
- `../../.nojekyll` (empty marker)
- `../../dist/` (generated deployment artifact; not committed)

## Check

Run `python scripts/build.py` and `python scripts/validate.py`. A build is valid only if it completes without placeholder errors and the validator confirms the generated pages and links. `check.md` records the result.

## Guardrails

- Root HTML is generated; never hand-edit it. Change data/templates and rebuild.
- Keep asset/page links relative and preserve the `prefix` root/subpage pattern.
- `og-card.png` is mandatory; the build must fail if it is missing rather than emitting a broken metadata image.
- Keep the site free of network dependencies and third-party embeds.
- `dist/` must stay untracked and must not include private sources, docs, or `.icm/`.
