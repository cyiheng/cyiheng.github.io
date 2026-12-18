# .icm — delivery route for the academic website

## Job

Turn an approved, source-verified academic profile into a maintainable public website, check every stage, and publish it with the owner's approval. The project root is the deliverable; this sidecar records the route and the evidence.

## Form

A four-stage **pipeline** with a builder loop:

1. **Content** — establish the approved fact base and provenance.
2. **Build** — render the static site from data and templates.
3. **QA** — verify structure, links, accessibility, privacy, and deployment readiness.
4. **Deploy** — prepare and (only with the owner's approval) publish.

The stage outputs live in their natural homes (`data/`, `docs/`, generated pages) rather than being duplicated. This folder holds the contracts and checks. The source archive is external and read-only; it is never copied here.

## Route

| Stage | Contract | Primary outputs | State |
| --- | --- | --- | --- |
| 01 Content | [01_content/CONTEXT.md](01_content/CONTEXT.md) | [content audit](../docs/content-audit.md), four [data](../data/) files | Complete; owner approved publication |
| 02 Build | [02_build/CONTEXT.md](02_build/CONTEXT.md) | Generated pages, sitemap, robots, `.nojekyll`, `dist/` | Complete; run `scripts/build.py` after any source edit |
| 03 QA | [03_qa/CONTEXT.md](03_qa/CONTEXT.md) | Validation results, QA evidence, privacy notes | Static checks pass; owner approved initial publication; headless-browser limitation recorded |
| 04 Deploy | [04_deploy/CONTEXT.md](04_deploy/CONTEXT.md) | Workflow, deployment guide, public repository | Complete; live at `https://cyiheng.github.io/` via workflow `50278973671` |

## Source of truth

- **Facts:** `../data/profile.json`, `../data/publications.json`, `../data/projects.json`, `../data/teaching.json`.
- **Provenance and resolution:** `../docs/content-audit.md` (evidence, not a second editable source).
- **Presentation:** `../templates/` and `../assets/css/style.css`.
- **Generated output:** root `index.html`, `pages/*.html`, `404.html`, `sitemap.xml`, `robots.txt`, `.nojekyll`. Do not edit by hand.
- **Release gate:** `../docs/privacy-checklist.md`. Publication requires the owner's explicit approval.
- **Private archive:** outside this project; read-only. Its absolute path is deliberately not recorded in committed files.

## Commands

Run from the project root:

```bash
python scripts/build.py
python scripts/validate.py
python scripts/build.py --output dist
```

## Invariants

- No invented credentials, publications, projects, collaborators, or affiliations. Published work only.
- Private source material, unpublished drafts, reports, theses, grant applications, and unapproved photographs stay out of the project.
- Only the confirmed institutional email is public; no phone, date of birth, nationality, home address, or personal email.
- Relative asset and page paths work at a site root and under a repository subpath.
- The data JSON is canonical; rendered pages are products. One fact gets one home.
- Every stage keeps its verdict in its `check.md`; a fail stops the route.
- No commit/push/repository publication without owner approval.
- The site must stay free of third-party fonts, analytics, tracking, forms, and backends.
- The validator must pass after any data/template change.

## State and next action

As of **18 December 2026**: the owner's corrections were incorporated — broader research framing, a reduced hero name, a chibi quick-navigation guide from the approved GitHub avatar, and removal of all public recognition/awards content. Content, build, and static QA are complete; the final internal build and `python scripts/validate.py` pass with 0 errors and 0 warnings. The owner approved publication, the public repository `https://github.com/cyiheng/cyiheng.github.io` was created, and the initial commit `313c0fb` was pushed. Workflow run `50278973671` succeeded and the site is live at `https://cyiheng.github.io/`. The automated environment still cannot capture browser screenshots, so future layout/theme changes should receive a real-browser visual and keyboard review. Next action for updates: edit `data/` and/or `templates/`, rebuild, validate, then commit and push. See [04_deploy/check.md](04_deploy/check.md).
