# 04_deploy — prepare (and only later execute) GitHub Pages deployment

## Purpose

Make publication a deliberate, reversible, owner-approved step. Prepare the workflow, settings, custom-domain path, and privacy gate. The initial release was approved by the owner and executed on 18 December 2026; do not re-publish automatically after future changes.

## Inputs

- The validated site and `dist/` build.
- `../../.github/workflows/pages.yml`.
- `../../docs/deployment-guide.md`.
- `../../docs/privacy-checklist.md` (signed by the owner before publication).
- The owner's explicit approval to create a public repository and push.

## Process

1. Complete every item in `docs/privacy-checklist.md`; obtain the owner's sign-off.
2. Verify `python scripts/build.py` and `python scripts/validate.py` pass on the final content.
3. Create the public repository `cyiheng.github.io` under the owner's GitHub account.
4. Initialize Git, commit the project (not `dist/`), push `main`.
5. Set **Settings → Pages → Build and deployment → Source = GitHub Actions**.
6. Confirm the workflow produces a green build and deploy; review the live URLs and metadata.
7. For a custom domain, add the CNAME, update `site.url`, rebuild, wait for DNS, and enforce HTTPS only when ready.

## Outputs

- `../../.github/workflows/pages.yml`
- `../../docs/deployment-guide.md`
- `../../docs/privacy-checklist.md` sign-off (completed before the initial release)
- `check.md`
- **Produced:** the public repository `https://github.com/cyiheng/cyiheng.github.io` and the live site `https://cyiheng.github.io/`.

## Check

Deployment passes when the workflow and instructions are present and valid, the owner-approved release gate is complete, and the workflow succeeds. This release was approved and executed on 18 December 2026; the live URLs and initial workflow run ID are recorded in `check.md`.

## Guardrails

- No GitHub repository, commit, push, or public release without explicit owner approval.
- Never upload the private source archive, `dist/` build folder, credentials, or unpublished material.
- Treat the repository as public in its entirety (source, docs, history), not only the Pages artifact.
- Do not attempt to work around a rejected gate by another route.
- If a privacy incident occurs after publication, stop, remove the content, and follow the incident steps in the deployment guide.
