# Yiheng Cao — academic website

A complete, lightweight personal academic website for **Yiheng Cao**, Assistant Professor at the Academy of Artificial Intelligence and Advanced Technology, Xi'an Jiaotong-Liverpool University, and member of the AI for Intelligent Healthcare and Biomedicine (AIHB) Research Centre.

The site is built from Yiheng's actual academic records. It is **live**, built and validated, and published through GitHub Pages after the owner's approval.

- **Public URL:** `https://cyiheng.github.io/`
- **Public repository:** `https://github.com/cyiheng/cyiheng.github.io`
- **Primary hosting:** GitHub Pages (free)
- **Alternative assessed:** pCloud — static HTML is possible, but it is not recommended as the primary host (see `docs/deployment-guide.md`)
- **Status date:** 18 December 2026

## 1. What is included

- A seven-page academic portfolio: **Home, About, Research, Publications, Teaching, CV, Contact**, plus a styled 404 page.
- 14 verified publications: 5 first-author papers, newest first, and 9 co-authored papers in an accessible collapsed disclosure.
- Verified education, appointments, teaching, and one funded NSFC RFIS-I project.
- Light and dark themes, responsive navigation, print-friendly CV, reduced-motion support, and keyboard-accessible controls.
- A small chibi quick-navigation guide based on the owner's GitHub avatar, rendered as a native disclosure menu and usable without JavaScript.
- Content separated from presentation: structured JSON data, HTML templates, and a dependency-free build script.
- A GitHub Pages workflow that rebuilds, validates, and deploys only a minimal `dist/` folder.
- A content audit, design rationale, deployment guide, maintenance guide, and a privacy checklist.

The site intentionally contains **no invented affiliations, publications, degrees, projects, or collaborators**. Only published papers are listed. The planned 2027 XJTLU teaching module and unapproved collaboration details were excluded at the owner's request.

## 2. Pages

| Page | Contents |
| --- | --- |
| Home | Name/title, current affiliation, short biography, research focus, selected first-author publications, profile links |
| About | Longer biography, research interests, education timeline, academic appointments |
| Research | Research statement, three current research directions, the funded project, code resources |
| Publications | First-author papers (newest first), co-authored papers in a native disclosure |
| Teaching | Delivered courses, levels, contact hours where verified, graduate co-mentoring |
| CV | Online CV: education, appointments, funding, teaching, publications summary |
| Contact | Institutional email, affiliation, GitHub, Google Scholar, ORCID |
| 404 | Gentle fallback linking back to the main sections |

Projects are integrated into Research because there is currently only one verified discrete project; a separate Projects page would be empty or repetitive. The `data/projects.json` model is ready if a dedicated page is warranted later.

## 3. Project structure

```text
yiheng-cao-academic-website/
├── README.md
├── AGENTS.md               # local agent/entry instructions
├── index.html              # generated home page
├── 404.html                # generated not-found page
├── sitemap.xml             # generated
├── robots.txt              # generated
├── .nojekyll               # empty; disables Jekyll on GitHub Pages
├── .gitignore
├── .github/
│   └── workflows/pages.yml # build, validate, deploy
├── .icm/                   # local ICM workflow records (not deployed)
├── assets/
│   ├── css/style.css
│   ├── js/site.js
│   ├── icons/favicon.svg
│   └── images/
│       ├── og-card.png
│       └── chibi-mascot.png
├── data/
│   ├── profile.json
│   ├── publications.json
│   ├── projects.json
│   └── teaching.json
├── docs/
│   ├── content-audit.md
│   ├── design-decisions.md
│   ├── deployment-guide.md
│   ├── maintenance-guide.md
│   └── privacy-checklist.md
├── downloads/              # public downloads; currently README only
├── pages/                  # generated subpages
├── scripts/
│   ├── build.py
│   ├── validate.py
│   └── make_og_card.py     # optional; needs Pillow
├── templates/              # hand-edited page shells and bodies
└── dist/                   # generated deployment artifact; ignored by Git
```

The root HTML and `pages/*.html` are committed so the site can be previewed and served directly, but they are **generated**. Edit `data/` or `templates/`, then rebuild. Do not hand-edit generated pages.

## 4. Quick start

Requirements: Python **3.10+** (tested with Python 3.12.14). The build and validator use only the standard library.

```bash
# Rebuild the site from data/*.json and templates/*.html
python scripts/build.py

# Run all structural, content, link, metadata, deployment, and privacy checks
python scripts/validate.py

# Optional: preview locally
python -m http.server 8000
# then open http://localhost:8000/
```

On Windows, the command may be `py` rather than `python`. To create the minimal deployment artifact:

```bash
python scripts/build.py --output dist
```

`dist/` is intentionally excluded from version control; the workflow recreates it on every deploy.

No Node.js, framework, package manager, or paid service is required. Regular rebuilding needs no third-party Python packages. Pillow is required only if you regenerate the social card with `scripts/make_og_card.py`.

## 5. Editing content

Start with the maintenance guide: [`docs/maintenance-guide.md`](docs/maintenance-guide.md). The short version:

- **Biography, title, affiliation, email, links, education, appointments:** `data/profile.json`.
- **Research statement, interests, directions:** `data/profile.json`.
- **Publications:** `data/publications.json`; update `counts` and keep year-descending order.
- **Funded project:** `data/projects.json`.
- **Teaching:** `data/teaching.json`.
- **Page structure/wording:** `templates/*.html` and fragment builders in `scripts/build.py`.
- **Visual styling:** `assets/css/style.css` custom properties.
- **Metadata, theme startup, social card:** `templates/base.html`, `assets/css/style.css`, `assets/images/og-card.png`.

After any change: rebuild, run `scripts/validate.py`, and review the affected page. The validator will fail loudly on missing fields, count mismatches, unsorted publication years, broken internal links, duplicate IDs, missing labels/alt text, stale canonical/sitemap entries, and unapproved document types.

### Adding a publication

Add a record to `first_author` or `co_author`, set `self_index` to the zero-based position of “Y. Cao” in the author list, add at least one verified public link, update `counts`, and rebuild. Only add published work. First-author items appear as full cards; co-authored items appear in the collapsed list. See the maintenance guide for the complete field table.

## 6. Verification

Run:

```bash
python scripts/build.py
python scripts/validate.py
```

The validator checks, among other things:

- required project, documentation, deployment, and ICM files;
- JSON structure, publication counts/order, valid links, unique IDs;
- built pages and internal anchors/links;
- semantic landmarks, page `lang`, viewport, unique IDs, image `alt` text, labelled controls;
- canonical, Open Graph/Twitter metadata, JSON-LD, sitemap and robots;
- `.nojekyll`, workflow contents, and repository hygiene;
- privacy red flags (unexpected emails, mobile-number patterns, private-information labels in HTML, local absolute paths, and document/archive files);
- required public content statements (affiliation, title, project, publications, teaching, contact links).

Contrast was also calculated for the central theme pairs: light body 14.83:1, light muted 5.08:1, light accent 8.52:1; dark body 14.46:1, dark muted 7.52:1, dark accent 6.93:1. These exceed 4.5:1.

**QA limitation:** the build environment could not launch a headless browser (a sandbox-related `OpenProcess`/`mojo` access-denied error), so this build has not been screenshot-tested or fully screen-reader tested. The static checks pass, contrast was calculated, and the owner approved the initial publication. A real-browser visual and keyboard review is still recommended for future changes. The limitation is recorded in `docs/privacy-checklist.md` and `.icm/03_qa/`.

## 7. Privacy and source material

The local private source archive (CV, thesis, reports, grant applications, publication PDFs, drafts) remains **outside** this project. Only approved, publication-ready facts and public links were used.

- Public email is the confirmed institutional address. The CV's personal email, telephone number, date of birth, nationality, and family information are not published.
- No professional photograph, CV PDF, thesis, paper PDF, report, grant application, or internal research image is included.
- The only image assets are the generated social card, the text-based favicon, and the owner-approved chibi avatar used for quick navigation.
- `downloads/` contains only its README.
- No analytics, tracking pixels, remote fonts, iframes, forms, or comments are loaded.
- The only browser storage is the theme preference (`localStorage` key `theme`).
- The site has no backend, credentials, or publishing code; publication was performed separately with the owner's approval and a manual push to GitHub.

The owner approved publication on 18 December 2026 and the completed [`docs/privacy-checklist.md`](docs/privacy-checklist.md) records that sign-off. The validator is a guard, not a substitute for review before future changes.

## 8. Deployment

The short version (full detail in [`docs/deployment-guide.md`](docs/deployment-guide.md)):

1. Complete the privacy checklist and approve publication.
2. Create the public GitHub repository `cyiheng.github.io` under the `cyiheng` account.
3. Initialize Git locally, commit, and push to `main`.
4. In **Settings → Pages**, set **Source** to **GitHub Actions**.
5. The included workflow rebuilds, validates, and deploys `dist/` to `https://cyiheng.github.io/`.

The workflow runs on pushes to `main` and can be started manually. It requests only `contents: read`, `pages: write`, and `id-token: write`. The initial deployment succeeded in workflow run **50278973671** on 18 December 2026 and the site is live at `https://cyiheng.github.io/`. A branch-deployment alternative and custom-domain steps (including DNS records, CNAME, updating `site.url`, and enforcing HTTPS) are in the deployment guide.

## 9. Design

The visual direction is **“Quiet Scholar”**: warm paper, deep ink, an oxblood accent, editorial serif headings, restrained sans-serif metadata, thin rules, and generous whitespace. It uses a system-font stack, so no remote fonts are requested. The Open Graph card and home hero use a restrained “motion phase” motif, and the bottom-right chibi adds a small, owner-requested way to move between pages.

- Light/dark mode follows the system by default; the header toggle persists a user choice.
- The mobile menu is keyboard-operable (`aria-expanded`, Escape to close), and links remain usable without JavaScript.
- A skip link, landmarks, focus-visible outlines, `aria-current`, labelled icon buttons, reduced-motion handling, and print styles are included.
- Deliberately limited: one subtle hero entrance, a small floating chibi quick-navigation control, native `<details>` for co-authors, and no carousels or stock photography. All motion is disabled by `prefers-reduced-motion`.
- The project is built to grow: a future publication filter, dedicated Projects page, approved portrait, CV PDF, self-hosted open fonts, more expressive motion, and a custom domain are all compatible with the current model.

Full rationale and trade-offs: [`docs/design-decisions.md`](docs/design-decisions.md).

## 10. Known limitations and next steps

- No professional photograph is present; none was approved.
- No downloadable CV PDF is present; the CV is an online page.
- No dedicated Projects page; one verified project is shown on Research and CV.
- No publication year/type filter; 5 first-author + 9 co-authored items remain scannable.
- The automated environment still cannot capture screenshots or run a screen-reader audit; a real-browser visual/accessibility review is recommended for future changes. The owner approved the initial publication.
- No XJTLU individual staff page was verified, so none is linked.
- The Google Scholar link uses the owner-provided `hl=fr` parameter.
- AgentQC is a workshop paper without a DOI; its official MICCAI satellite page and OpenReview record are used.
- The `og-card.png` must be regenerated if the name/title/affiliation changes; the build intentionally fails if it is missing.

## 11. Source and audit trail

- [`docs/content-audit.md`](docs/content-audit.md) records where each fact came from, how conflicts were resolved, and what was excluded.
- [`docs/privacy-checklist.md`](docs/privacy-checklist.md) is the release gate.
- [`docs/design-decisions.md`](docs/design-decisions.md) records the architecture/design choices and deviations from the original Phase 3 proposal.
- [`docs/deployment-guide.md`](docs/deployment-guide.md) includes the pCloud assessment and GitHub Pages/custom-domain instructions.
- `.icm/` holds the local stage records for this build. It is not part of the deployed artifact.

## 12. Licence and ownership

No open-source licence file is included. The website is a personal academic site for Yiheng Cao; the text, publication metadata, and personal materials remain his. Publication metadata and external links are provided for scholarly discovery, and copyright in the underlying papers remains with their respective publishers/authors. No paper PDFs are redistributed.

For questions about this local build, contact the owner through the public email shown on the Contact page. Do not commit private source documents or unpublished material.
