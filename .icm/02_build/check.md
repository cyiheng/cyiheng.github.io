pass

# 02_build check

**Checked:** 18 December 2026. **Verdict:** pass.

## Evidence

- `python scripts/build.py` completed and wrote:
  - `index.html`
  - `pages/about.html`, `pages/research.html`, `pages/publications.html`, `pages/teaching.html`, `pages/cv.html`, `pages/contact.html`
  - `404.html`, `sitemap.xml`, `robots.txt`
  - `.nojekyll` (empty marker)
- The build reported **8 pages**, matching the seven navigation pages plus the 404 page.
- Composition guards passed: the publication set is 5 first-author plus 9 co-author; links use the root/subpath `prefix` pattern; external links are ordinary semantic anchors.
- `assets/images/og-card.png` exists at 1200×630 and is referenced by absolute social metadata; `assets/icons/favicon.svg` exists; `assets/images/chibi-mascot.png` exists at 320×205.
- Every page is rendered with the owner-approved chibi quick-navigation `<details>` menu, built from the same `NAV` list as the header. The current page is marked in both navigation lists; the avatar image is local and has an empty `alt` because the summary carries the action label.
- The home page uses the broadened research focus from `data/profile.json`; no honours/recognition markup is generated.
- The build output has no unreplaced `{{...}}` placeholders. The validator confirms required generated pages, sitemap, robots, `.nojekyll`, and required static assets.
- The homepage brand line and focus label are data-driven from `profile.json`; the site was rebuilt after those changes.
- `dist/` is generated separately with `--output dist`; it is ignored by Git and is not a source folder.

## Limit

`check.md` verifies the build product, not its browser rendering. The browser/visual gate is tracked in `03_qa/check.md` and `docs/privacy-checklist.md`.
