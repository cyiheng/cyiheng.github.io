# Maintenance guide

This guide is for maintaining the site after the initial local build. The site is a pre-rendered static site: edit JSON/templates, rebuild, validate, and only then deploy. Do not edit generated pages by hand.

## 1. Requirements and quick start

- Python **3.10 or newer** for the build and validation scripts. The build uses only the standard library.
- Pillow is needed **only** if you regenerate the Open Graph image with `scripts/make_og_card.py`; it is not needed to build or validate the site.
- A modern browser for review.
- Git and a GitHub account are needed only for deployment.

From the project root:

```bash
python scripts/build.py
python scripts/validate.py
```

`build.py` regenerates the public pages and `.nojekyll`. `validate.py` must report `PASS` before committing or pushing. To create a deployment-only folder:

```bash
python scripts/build.py --output dist
```

On Windows the interpreter may be `py` instead of `python`; use whichever is installed. The build is deterministic apart from the copyright year, which is taken from the current date.

## 2. Project map

| Path | Role |
| --- | --- |
| `data/profile.json` | Identity, site URL, biography, research text, `focus`, education, appointments, public links |
| `data/publications.json` | Five first-author and nine co-authored publication records |
| `data/projects.json` | Verified funded project (currently one NSFC RFIS-I project) |
| `data/teaching.json` | Delivered teaching and current co-mentoring |
| `templates/base.html` | Shared document shell, head, metadata, skip link, main landmark |
| `templates/*.html` | Page bodies with `{{placeholder}}` slots |
| `scripts/build.py` | Renderer, fragment builders, data validation, output writer |
| `scripts/validate.py` | Repository/site validator |
| `scripts/make_og_card.py` | Optional social-card generator (Pillow) |
| `assets/css/style.css` | Design tokens, layout, themes, responsive/print rules |
| `assets/js/site.js` | Theme preference, mobile navigation, and mascot dismiss/label behaviour (progressive enhancement) |
| `assets/images/og-card.png` | 1200×630 social card used by Open Graph/Twitter tags |
| `assets/images/chibi-mascot.png` | Owner-approved chibi avatar used by the quick-navigation control |
| `assets/icons/favicon.svg` | Favicon |
| `downloads/` | Public downloads; currently documentation only |
| `.github/workflows/pages.yml` | Optional build/validate/deploy workflow |
| `docs/` | Content audit, design decisions, deployment, maintenance, privacy checklist |
| `.icm/` | Local project workflow records; not part of the deployed artifact |
| Root `index.html`, `pages/*.html`, `404.html`, `sitemap.xml`, `robots.txt` | Generated output. Edit the source, not these files |

The committed root HTML lets the owner preview the site without running the build. The `dist/` folder is generated and ignored by Git. Never edit root generated pages directly: the next build overwrites them.

## 3. Where to change what

### Name, title, affiliation, email, links

Edit `data/profile.json`:

- `site.url` — canonical base URL. It must be `https://.../` with a trailing slash. Changing it changes canonical tags, `sitemap.xml`, social URLs, and JSON-LD.
- `site.last_updated` — shown in the footer; update when the public content materially changes.
- `name`, `name_zh`, `position`, `affiliation.university`, `affiliation.unit`, `affiliation.centre`, `affiliation.location`, `affiliation.start`.
- `email` — the only email published. Do not add a personal address.
- `focus` — the short label in the home “At a glance” card.
- `links` — public profile links. Each item needs `label`, `url`, and `handle`. The `icon` key is reserved for future use; current templates do not render icons. Keep only verified profiles.

The header brand, footer, Contact page, CV, and structured data all read from this file.

### Biography and research text

- `bio_short` — one short home-page paragraph.
- `bio` — array of longer About paragraphs.
- `research_statement` — one paragraph on the Research page.
- `research_interests` — short tags.
- `research_directions` — array of `{ "title", "description" }`.

Keep claims specific and verifiable. Do not add unpublished collaborations or planned teaching to these fields.

### Education and appointments

- `education`: each entry needs `degree`, `institution`, `location`, `start`, `end`; optional `thesis`, `thesis_en`, `supervisors`, `note`. Dates are displayed as month/year for education and appointments. Do not add exact days unless intentionally approved.
- `appointments`: `role`, `organisation`, optional `unit`, `location`, `start`, `end`.
- Honour/award items are not part of the public data model; the owner asked for them to be omitted.

### Publications

`data/publications.json` has:

```json
{
  "counts": { "first_author": 5, "co_author": 9 },
  "first_author": [],
  "co_author": []
}
```

Each publication record uses:

| Field | Required | Meaning |
| --- | --- | --- |
| `id` | Yes | Unique lowercase slug; used as the HTML anchor |
| `title` | Yes | Published title |
| `authors` | Yes | Author list in your preferred citation style |
| `self_index` | Yes | Zero-based index of “Y. Cao” in `authors`; that name is emphasised |
| `venue` | Yes | Full venue name |
| `venue_short` | Yes | Short venue label used in compact/CV listings |
| `details` | No | Volume/issue/pages/location/format, shown after the venue |
| `type` | Yes | `journal` or `conference` |
| `year` | Yes | Numeric year |
| `links` | Yes | At least one `{ "label", "url" }`; first link is used for compact cards |

To add a publication:

1. Put the record in `first_author` or `co_author`, with the correct author order.
2. Update `counts.first_author` / `counts.co_author` so they match array lengths. The validator fails on a mismatch.
3. Keep each group sorted by descending `year`. Within a year, place the newer/most relevant item first; the validator checks year order, not month order.
4. Add a public link: a DOI (`https://doi.org/...`), a HAL record, an open-access page, or a code repository. Do not add a link you have not checked.
5. Add the paper only if it is published. Do not list drafts, under-review items, or rejected submissions.
6. Run `python scripts/build.py` and `python scripts/validate.py`.

For first-author papers, the site displays a full card. For co-authored papers, the site renders them inside a collapsed disclosure; the disclosure opens with keyboard or click and works without JavaScript. AgentQC is included as a workshop paper under the co-author group; it has no DOI, so its links are the official MICCAI satellite page and OpenReview. The 2021 and 2022 NSS/MIC records use HAL. BDFM uses the final 2026 journal title and the final volume/issue/pages.

### Projects

`data/projects.json` currently has one project with `title`, `role`, `funder`, `scheme`, `start`, `end`, `status`. The Research page and CV render it. The public version is intentionally minimal: no grant amount and no grant number. Do not re-add those unless the owner explicitly approves making them public. A dedicated Projects page does not exist; if more projects are added later, add a page template and a page spec in `build.py`.

### Teaching

`data/teaching.json` has `areas` and `entries`. Each entry uses `role`, `institution`, `courses` (array), `level`, optional `hours`, and `period`. The current page intentionally lists only delivered teaching and co-mentoring from the verified CV. Planned modules and untitled collaboration details are excluded.

### Navigation and page structure

Navigation is the `NAV` list in `scripts/build.py`. To add a page, also add a template, a page entry in `page_specs()`, and a link if appropriate. A new page must remain in the sitemap and navigation validation. This is a code change; the validator is the safety net.

The bottom-right chibi quick-navigation control is rendered by `build_mascot()` on every page. It reuses the same `NAV` list, marks the current page with `aria-current="page"`, and is a native `<details>` element so it still opens without JavaScript. `site.js` only updates the summary label and closes the menu on Escape or an outside click. The menu is labelled “Quick navigation” and is independent of the primary header navigation.

### Styling

`assets/css/style.css` uses CSS custom properties at the top of the file. Change the semantic tokens (surface, ink, accent, border, shadow, spacing) rather than hard-coding colours in page markup. After changing a foreground/background pair, recalculate contrast; the current central pairs are 5.08:1 or higher, and several are above 8:1. Keep the system-font stack unless you deliberately decide to self-host fonts.

The public site loads no remote CSS, fonts, scripts, analytics, or images. Keep it that way unless a specific later feature requires a considered exception.

### Assets

- `assets/icons/favicon.svg` is the tab icon.
- `assets/images/og-card.png` is required by `build.py`. If it is missing, the build raises a clear error. Regenerate it with `python scripts/make_og_card.py` (Pillow required) or restore the PNG.
- `assets/images/chibi-mascot.png` is the 320×205 owner-approved chibi avatar used by the quick-navigation control. It is the owner's public GitHub avatar, cropped with transparent padding; do not replace it with an unapproved image. The image has an empty `alt` because the enclosing `<summary>` carries the accessible label “Open quick navigation”. If you regenerate it, keep the aspect ratio and update the `width`/`height` in `build_mascot()`.
- The validator’s `allowed_images` list permits only `og-card.png` and `chibi-mascot.png`. Add another image only after the owner has approved it, the licence is clear, and no private material is revealed; then update the allow-list with a short reason. Prefer a relative image path from the project root.
- There is currently no portrait slot on the Home page. Adding a photographic portrait requires a template/CSS change, not just dropping a file into `assets/images/`.

### Public CV PDF

No public CV PDF is included. The online CV is generated from `data/profile.json`, `data/projects.json`, `data/teaching.json`, and `data/publications.json`. If a PDF is approved later:

1. Redact private contact details, family information, unpublished items, and third-party copyrighted material.
2. Place it in `downloads/` with a clear name.
3. Add a link in `templates/cv.html` and mention it in `downloads/README.md`.
4. Rebuild and check the link with the validator.

Do not copy the private source CV, thesis, reports, grant applications, or paper PDFs into the project.

## 4. Rebuild, validate, and review

Always:

```bash
python scripts/build.py
python scripts/validate.py
```

The validator checks, among other things:

- required deployed and repository files (`README`, docs, privacy checklist, ICM records, workflow, `.nojekyll`);
- JSON parseability and required data fields;
- publication counts, ordering, unique IDs, and public links;
- page structure, unique IDs, internal anchor/link targets, image `alt` text, form/control labels, and section landmarks;
- canonical/OG/Twitter metadata, JSON-LD, sitemap/robots;
- absence of local absolute paths, private labels, and common private document formats.

Before declaring a change complete:

1. Open the page on desktop and a narrow viewport.
2. Toggle light/dark mode; reload and confirm the preference persists.
3. Navigate the mobile menu with keyboard (Tab, Enter, Escape).
4. Open the chibi quick-navigation menu by keyboard and pointer, follow a page link, and close it with Escape or an outside click. Confirm the current page is marked in both navigation lists.
5. Verify every changed external link.
6. Confirm the privacy checklist still holds.
7. Do not push until `validate.py` reports PASS.

## 5. Deployment updates

See `docs/deployment-guide.md` for initial setup and custom domains.

- With Actions: push the source changes to `main`; the workflow rebuilds, validates, and deploys `dist/`.
- With branch deployment: rebuild locally, commit the generated HTML, push, and wait for Pages to publish.
- Do not commit `dist/` to Git. It is generated by the workflow.
- The footer shows the current year; a rebuild at the start of a new year updates it.

## 6. Privacy and content discipline

Before every public update:

- Do not add phone numbers, date of birth, nationality, personal email, home address, identification documents, financial records, or family information.
- Do not add unpublished drafts, grant applications, internal reports, thesis, or unapproved figures.
- Do not add logs, environment files, credentials, `localStorage` exports, or screenshots of private accounts.
- Do not add automatic content that mentions unpublished research, private collaborations, or unapproved individuals.
- Keep external links limited to public DOI/HAL/publisher/workshop records and the author's code repositories.
- The validator is a guard, not the review. Read `docs/privacy-checklist.md` and have the owner sign off.

The private source archive stays outside this folder. Do not move, copy, or commit it. Do not add a `.env`, API token, or deployment secret to the project.

## 7. Common problems

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `KeyError: '...'` from a template | A `{{placeholder}}` has no matching entry in `page_specs()` | Add the context key or correct the template name |
| Validator reports count mismatch | `counts` in `publications.json` not updated | Update to match the arrays |
| Validator reports ordering | A paper is out of descending year order | Reorder the group |
| Build says `og-card.png` missing | Social image deleted/renamed | Restore it or run `make_og_card.py` |
| Deploy fails at Pages | Pages source not set to GitHub Actions | Set it in Settings → Pages and re-run |
| CSS/JS missing in a subpage | A prefix or root-relative path was added | Use the `prefix` pattern; keep internal links relative |
| Validator flags a local absolute path | A local machine path was pasted into a doc or page | Replace it with a project-relative path or public URL |
| Canonical URL still shows the old address | `site.url` not changed or site not rebuilt | Update `site.url`, rebuild, validate |

## 8. Current QA limitations

The build environment could not launch a headless browser (Chrome exited with a sandbox-related `OpenProcess`/`mojo` access-denied error), so there is no automated screenshot and no full browser layout run in this project. The validator performs static structural checks, and contrast was calculated from the theme tokens. The owner accepted this limitation and approved initial publication on 18 December 2026. A real-browser review, including a keyboard/screen-reader pass, was not performed and remains a recommended follow-up. This limitation is also recorded in the QA checklist.
