pass

# 04_deploy check

**Checked:** 18 December 2026. **Verdict:** pass for preparation only. **No deployment was executed.**

## Evidence

- `.github/workflows/pages.yml` is present and deploys the `dist/` artifact with the current GitHub Actions Pages flow (`configure-pages`, `upload-pages-artifact`, `deploy-pages`). It uses `contents: read`, `pages: write`, and `id-token: write`; the deploy job targets the `github-pages` environment.
- `docs/deployment-guide.md` covers: preflight, repository naming (`cyiheng.github.io`), Git initialization/commit/push, enabling Pages via Settings → Pages → Source = GitHub Actions, post-deploy verification, everyday updates, branch-deployment alternative, custom-domain DNS/CNAME/site.url/HTTPS, pCloud's limits, and rollback/incident steps.
- `docs/privacy-checklist.md` exists, is marked **prepared, not signed, not published**, and is the release gate.
- `dist/` is buildable from the validated root project and is excluded from Git; root generated pages are also reproducible from data/templates.
- No GitHub repository was created, no credentials were used for writing, no commit/push was made, and no public URL is claimed.
- The private source archive remains outside this project and is not part of any build output.

## Required before actual deployment

1. Owner completes and signs `docs/privacy-checklist.md`.
2. Owner explicitly approves creating a public repository and pushing.
3. Current `python scripts/build.py` and `python scripts/validate.py` pass on the final tree.
4. Workflow run succeeds; owner checks the live site and metadata.
5. Record the repository URL and workflow run here when it happens.

Deployment remains a human-gated next step, not a completed output.
