# Design and architecture decisions

## 1. Brief

The site is a personal academic portfolio for Yiheng Cao, an Assistant Professor at Xi'an Jiaotong-Liverpool University. It must be credible, readable, maintainable, free to host on GitHub Pages, and strictly limited to verified information. It must not expose the private source archive. The reviewed site was published on 18 December 2026 at `https://cyiheng.github.io/`, from the public repository `https://github.com/cyiheng/cyiheng.github.io`.

## 2. Architecture

### Chosen approach

A small **pre-rendered static site**:

- `data/*.json` is the structured content model (`profile`, `publications`, `projects`, `teaching`).
- `templates/*.html` contains the page structure and reusable markup.
- `scripts/build.py` is a standard-library Python build script. It reads the JSON, validates data shape, composes HTML, writes the public pages at the project root, and can write a deployment copy to `dist/`.
- `assets/css/style.css` and `assets/js/site.js` are hand-written and dependency-free.
- The generated HTML is committed, so the site has no server-side runtime.

This keeps content separate from presentation while remaining inspectable by a non-specialist. A small build script is enough for seven pages and fourteen publications. A content-only edit does not require touching markup.

### Alternatives considered

- **Astro, Hugo or Jekyll:** capable, but they add a dependency, a toolchain, and a second mental model for a site of this size. The build here is deliberately narrow and uses only the Python standard library.
- **Client-side rendering from JSON:** would make reading dependent on JavaScript and create avoidable accessibility/SEO risk. Static HTML is faster and more robust.
- **Dynamic backend or database:** unnecessary; there are no accounts, comments, forms, or private dashboards.

### Build and deployment model

- `python scripts/build.py` updates `index.html`, `pages/*.html`, `404.html`, `sitemap.xml` and `robots.txt` in place and ensures `.nojekyll` is an empty marker.
- `python scripts/build.py --output dist` creates a minimal deployable directory containing the generated pages and assets.
- `python scripts/validate.py` checks the content model, built HTML, internal links, metadata, accessibility basics, deployment files, and privacy guardrails.
- `.github/workflows/pages.yml` rebuilds, validates, and deploys `dist/` through GitHub Pages when the owner later creates the repository and enables Pages.
- Root HTML is generated. Editing it by hand will be overwritten; edit data/templates and rebuild.

## 3. Information architecture

| Page | Purpose |
| --- | --- |
| Home | Identity, current role, short biography, research focus, selected first-author work, profile links |
| About | Longer biography, research interests, education, appointments |
| Research | Research statement, three research directions, funded project, code resources |
| Publications | Five first-author papers first; nine co-authored papers in a native disclosure, newest first |
| Teaching | Delivered courses, levels/hours where known, and graduate co-mentoring |
| CV | Concise online CV: education, appointments, funding, teaching, publications summary |
| Contact | Public email, affiliation, GitHub, Google Scholar, ORCID |
| 404 | Graceful not-found page with links back into the site |

**Projects:** the only verified discrete funded project is the NSFC RFIS-I project. It is presented on the Research page and in the CV rather than as a separate, thin Projects page. The `data/projects.json` model is ready for a dedicated page if more projects are added. This was part of the approved plan.

**Teaching:** the planned 2027 XJTLU module is not shown; only delivered/current teaching from the CV is shown.

## 4. Visual direction — “Quiet Scholar”

- **Palette:** warm ivory paper (`#f8f5ef`), deep ink (`#1c2222`), oxblood accent (`#7c2d2a`), and muted teal for secondary markers. Dark mode uses warm off-white on near-black (`#121415`) with a softer rose accent.
- **Typography:** a system-first editorial serif stack for display and body headings, with a restrained sans-serif stack for navigation, labels, metadata, and UI. No remote font request is made. This was a deliberate change from the earlier idea of self-hosting open-licensed fonts: avoiding binary font files and third-party requests keeps the site lean and privacy-preserving. Self-hosted fonts remain a future option.
- **Layout:** a 1120 px maximum measure, a calm two-column home hero, left-aligned editorial sections, thin rules, numbered section labels, and generous whitespace. The article measure is kept readable rather than spanning the full viewport.
- **Signature detail:** the Open Graph card and home hero use a restrained “motion phase” motif — concentric rings suggesting temporal sampling — rather than decorative medical images or stock photography.
- **Interaction:** a subtle entrance animation for the home hero, a small floating chibi quick-navigation guide, short colour/opacity transitions, and a sticky header. `prefers-reduced-motion` disables all animation and smooth scrolling. There are no carousels, parallax effects, counters, or tracking. The chibi idle float is the only continuous motion.
- **Themes:** system preference is respected by default; the header toggle sets `data-theme` and persists the choice in `localStorage`. A small inline head script prevents a flash of the wrong theme. If JavaScript is unavailable, content remains readable and the navigation remains usable (it wraps).
- **Name scale:** at the owner's request, the home name was reduced from a maximum of 7rem to 4.25rem (mobile override 3.2rem), so it reads as an editorial masthead rather than dominating the first viewport.
- **Mascot and quick navigation:** the owner's public GitHub avatar is cropped to 320×205 and self-hosted as the chibi guide in the bottom-right corner. It is not a portrait or research image. Its “Explore” summary opens a native `<details>` menu listing every primary page, with the current page marked. All links work without JavaScript; `site.js` only updates the summary label and closes the menu on Escape or an outside click.
- **No photograph:** no approved professional photograph was supplied. The design is typographic and uses the initials “YC”; no placeholder portrait or stock image was used. The chibi avatar is a separately approved navigation illustration, not a substitute portrait.

## 5. Accessibility and semantics

- Semantic landmarks (`header`, `nav`, `main`, `section`, `footer`), one `h1` per page, ordered headings, and a skip link to `#main`.
- Visible `:focus-visible` outlines, keyboard-operable theme toggle and mobile menu, `aria-expanded`/`aria-controls` on the menu button, `aria-current="page"` in both the primary and quick navigation, and descriptive labels for icon-only buttons. The validator checks every `aria-current` link points at the current page.
- The co-author list and the chibi quick-navigation menu use native `<details>` disclosures and work without JavaScript. The quick-navigation summary has an accessible label, its image is decorative (`alt=""`), and Escape/outside-click closing is progressive enhancement.
- External links use ordinary links (no forced new tab). No external scripts, iframes, analytics, remote fonts, or remote images are loaded; the mascot is self-hosted.
- Contrast ratios were calculated for the central text pairs:

| Pair | Ratio |
| --- | --- |
| Light: body ink on background | 14.83:1 |
| Light: soft ink on background | 9.05:1 |
| Light: muted ink on background | 5.08:1 |
| Light: accent on background | 8.52:1 |
| Dark: body ink on background | 14.46:1 |
| Dark: soft ink on background | 10.86:1 |
| Dark: muted ink on background | 7.52:1 |
| Dark: accent on background | 6.93:1 |
| Light: mascot accent on accent-soft | 7.53:1 |
| Light: mascot muted on surface | 4.70:1 |
| Dark: mascot accent on accent-soft | 6.16:1 |
| Dark: mascot muted on surface | 6.67:1 |

All are above 4.5:1. The validator also checks the presence of landmarks, page language, unique IDs, labelled controls, image alternatives, canonical URLs, social metadata, and JSON-LD. A full screen-reader/browser accessibility audit was not possible in the build environment; this is documented as a QA limitation rather than claimed as passed.

## 6. Responsive and print behaviour

- Breakpoints at 900 px, 680 px, and 420 px progressively collapse the hero, timelines, publication grid, and navigation.
- The mobile menu becomes a full-width navigation panel; the theme control remains reachable.
- At narrow widths the chibi figure shrinks to 72 px and its menu remains inside the viewport with a scroll cap.
- A print stylesheet hides the header/footer controls, the theme and navigation controls, and the mascot, and removes decorative shadows so the CV page can be printed cleanly.
- Page assets are local relative paths. Root pages use `assets/...` and `pages/...`; subpages use `../assets/...` and `../pages/...`, so the site works at the user-site root and remains relocatable under a project subpath if the site URL is updated.

## 7. Metadata and discoverability

- Per-page titles and descriptions, canonical URLs, Open Graph and Twitter card tags, and a 1200×630 typographic social image.
- JSON-LD `Person` (with `sameAs` links) on the Home page.
- `sitemap.xml` and `robots.txt`.
- `.nojekyll` is an empty marker so GitHub Pages serves files without Jekyll processing.
- No analytics or tracking. The site cannot observe visitors.

## 8. Privacy and security

- No private source documents are copied into the project. The privacy checklist and validator block common document/archive formats, unexpected email addresses, phone-like strings, private labels in HTML, and local absolute paths.
- The only email shown is the confirmed institutional address. The CV's personal email, telephone number, date of birth, and nationality are not displayed.
- Only published papers are listed. Unpublished drafts, rejected grant applications, internal figures, and unapproved images are excluded.
- No contact form, comments, login, cookies, analytics, or third-party embeds. Theme preference is the only stored value.
- Publication links point to public DOI/HAL/publisher/workshop records and author-provided code repositories. PDFs of the papers are not redistributed.

## 9. Why not pCloud as the primary host?

pCloud public folders can serve static HTML (a Premium/Business feature), but the platform is primarily a file-sharing service. Its public folder is a shared directory, which makes accidental exposure of adjacent files a real risk; the help documentation does not present a first-class Git-to-site deployment workflow or a built-in custom-domain flow. A personal academic site benefits from version control, reviewable changes, free HTTPS, branch/actions deployment, and a clean public-only repository boundary. GitHub Pages is therefore the primary target. The pCloud analysis is recorded in the deployment guide for reference.

## 10. Deliberate limitations and future options

- No approved photo, CV PDF, or project page was added. These should be added only when the owner supplies/approves the material.
- Publication filters are not implemented. With 5 + 9 records, the first-author list plus co-author disclosure remains scannable and the data retains `year`/`type` fields for a future filter.
- No public staff profile page was verified, so the site does not link to one. AIAT/AIHB official pages are the reference.
- The site can grow later without changing hosting: a custom domain (with automatic HTTPS), self-hosted open fonts, a dedicated Projects page, a publication filter, a fuller CV PDF, and more expressive motion are all compatible with the current structure. Any addition should preserve the readability, privacy, and accessibility constraints above.
