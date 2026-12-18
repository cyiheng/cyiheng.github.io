# AGENTS.md

This is **Yiheng Cao's academic website**, a local static-site project. Read `.icm/CONTEXT.md` first for the delivery route and stage contracts. Do not treat this file as a content store.

## Where to go

- **Edit verified facts:** `data/profile.json`, `data/publications.json`, `data/projects.json`, `data/teaching.json`.
- **Edit page structure/copy:** `templates/*.html`; fragment logic is in `scripts/build.py`.
- **Edit visual design:** `assets/css/style.css`.
- **Build:** `python scripts/build.py` (add `--output dist` for the deployment folder).
- **Validate:** `python scripts/validate.py`.
- **Content provenance:** `docs/content-audit.md`.
- **Design rationale:** `docs/design-decisions.md`.
- **Deployment and custom domain:** `docs/deployment-guide.md`.
- **Maintenance/field guide:** `docs/maintenance-guide.md`.
- **Release gate and privacy:** `docs/privacy-checklist.md`.
- **Stage contracts and evidence:** `.icm/`.

## Rules

- Never invent or infer credentials, publications, affiliations, awards, projects, or collaborators. Only published work may appear.
- The private academic source archive stays **outside** this project. Never copy, move, upload, or commit its documents or images.
- Keep the site free of private contact data, unpublished material, and unapproved photographs. Do not weaken the privacy checks.
- Never create a public repository, commit/push, or publish without the owner's explicit approval.
- Do not edit generated `index.html`, `pages/*.html`, `404.html`, `sitemap.xml`, or `robots.txt` by hand. Edit data/templates, then rebuild.
- Do not `git add` or commit `dist/`, virtual environments, private folders, or source documents.
- Keep edits scoped to this project; do not modify unrelated workspace content.
- Use Python 3.10+; the build/validator require only the standard library. Pillow is optional, for regenerating the social card.
- Treat ICU/UTF-8 text with care: the footer includes `曹毅恒` and publication titles include `–`, `é`, and other Unicode characters.
- After any content/template change: rebuild, run the validator, review the affected page, and update `docs/content-audit.md` or `.icm` evidence if the fact base changes.
- A real-browser visual/accessibility review is still a release gate; the headless browser was unavailable in this environment.
