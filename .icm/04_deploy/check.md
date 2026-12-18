pass

# 04_deploy check

**Checked:** 18 December 2026. **Verdict:** pass. The owner approved publication, the repository was created, the first workflow succeeded, and the live site is reachable.

## Evidence

- Public repository: `https://github.com/cyiheng/cyiheng.github.io` (homepage `https://cyiheng.github.io/`, default branch `main`).
- GitHub Pages source is **GitHub Actions** (`build_type: workflow`). The initial workflow run `50278973671` — `https://github.com/cyiheng/cyiheng.github.io/actions/runs/50278973671` — completed with conclusion `success`.
- `web_fetch` returned HTTP 200 and the rendered content for both `https://cyiheng.github.io/` and `https://cyiheng.github.io/pages/publications.html` after the deploy.
- `docs/privacy-checklist.md` was approved by the owner and records the initial public release on 18 December 2026.
- `.github/workflows/pages.yml` uses the current Pages flow (`configure-pages`, `upload-pages-artifact`, `deploy-pages`) with `contents: read`, `pages: write`, and `id-token: write`; it deploys `dist/`.
- `docs/deployment-guide.md` covers preflight, repository naming, Git setup, enabling Pages, verification, updates, branch deployment, custom domains, pCloud limits, and rollback/incident steps.
- `dist/` is excluded from Git; generated root pages remain reproducible from data and templates. No credentials are committed.
- The private source archive remains outside the repository and is not part of any build output.

## Follow-up (not a deployment failure)

- A final documentation/ICM update commit triggers the same workflow; verify its result in GitHub Actions. The public repository and site already exist.
- Temporary publication credentials are kept outside the repository and removed after the final push.
- Headless-browser visual QA was unavailable; the owner accepted static QA and publication. A real-browser review remains a recommended follow-up. See `../03_qa/check.md`.
