pass

# 03_qa check

**Checked:** 18 December 2026. **Verdict:** pass for static/automated QA. The owner accepted this limit and approved publication on 18 December 2026; a real-browser visual, keyboard, and screen-reader review remains a recommended follow-up and was not performed.

## Evidence

- Rebuilt the site, then ran `python scripts/validate.py`; final output: **PASS, 0 errors, 0 warnings**. It checks required files, internal links and assets, data shape, composition counts, sitemap/robots, metadata, local-path/private-data scans, and that the no-JS menu still keeps navigation usable. The revised rule allows the current-page marker in both the primary and quick navigation and verifies every `aria-current` target.
- The chibi quick-navigation control is present on every page; its only image is the allow-listed `chibi-mascot.png`. The validator allows only `og-card.png` and `chibi-mascot.png` as image assets.
- Internal navigation and assets were checked under both the site-root and subpage path conventions across the generated HTML.
- Publication links were verified against publisher/DOI, HAL, Crossref, MICCAI/ISBI/ICBBE, or workshop/OpenReview records. Where no DOI exists (NSS/MIC 2021/2022; AgentQC workshop), the site uses a verified HAL or official workshop link. External check: 24 links in the generated HTML, reviewed manually; the validator does not fetch them at runtime.
- Contrast audit of the central theme pairs: all text/background pairs exceed 4.5:1, with the lowest light-theme value at 5.08:1 and lowest dark-theme value at 6.93:1. Mascot-specific pairs also pass: light accent on accent-soft 7.53:1, light muted on surface 4.70:1, dark accent on accent-soft 6.16:1, dark muted on surface 6.67:1.
- Accessibility markup present: skip link, `main id="main" tabindex="-1"`, landmark header/nav/main/footer, a second labelled quick-navigation nav inside the chibi details, labelled theme and menu buttons, `aria-expanded`/`aria-controls`, visible focus styles, `aria-current="page"` in both navs, semantic publication lists, native `<details>` disclosures, and `prefers-reduced-motion` handling.
- No-JS behavior verified from the markup/CSS: the mobile menu button is hidden, navigation remains usable through native links, and the site does not rely on JavaScript for content.
- Privacy/static scan: no unexpected local absolute paths, phone numbers, dates of birth, national ID numbers, private email addresses, analytics, forms, third-party embeds, or unapproved images. The only image assets are the generated social card, the text-based favicon, and the owner-approved chibi avatar. No source document, unpublished draft, or private archive file is inside the project.
- `.gitignore` excludes generated `dist/`, environments, caches, IDE files, and private-material patterns. `.nojekyll` is an empty marker.
- Post-build script checks: `node --check assets/js/site.js` passed; all 8 generated pages include the mascot; no generated page contains the old “Best Student”/“nominee” recognition text; every navigation page has exactly two `aria-current="page"` markers (primary plus quick navigation).
- The 404 page is complete and includes navigation back to the home page. The generated pages contain no recognition/awards content; the primary and quick navigation both mark the current page.
- QA limitations are recorded rather than hidden: headless Chrome/Edge could not start in this environment (mojo/crashpad access denied), so no screenshot-based visual comparison or automated browser keyboard/screen-reader run was performed. Desktop/mobile visual review, keyboard traversal, and a screen-reader smoke test were **not** performed.
- The owner reviewed the static evidence, accepted the limitation, and approved publication on 18 December 2026. The site was deployed the same day.

## Follow-up gate

`docs/privacy-checklist.md` was approved; the site is published. The browser-review limitation is disclosed and remains a recommended follow-up for any future redesign. Reproduce this QA stage after each content or design change.
