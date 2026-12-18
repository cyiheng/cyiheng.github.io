# 04_deploy — prepare (and only later execute) GitHub Pages deployment

## Purpose

Make publication a deliberate, reversible, owner-approved step. Prepare the workflow, settings, custom-domain path, and privacy gate; never publish automatically from this workspace.

## Inputs

- The validated site and `dist/` build.
- `../../.github/workflows/pages.yml`.
- `../../docs/deployment-guide.md`.
- `../../docs/privacy-checklist.md` (signed by the owner before publication).
- The owner's explicit approval to create a public repository and push.

## Process

1. Complete every item in `docs/privacy-checklist.md`; obtain the owner's sign-off.
2. Verify `python scripts/build.py` and `python scripts/validate.py` pass on the final content.
3. Optionally create the public repository `cyiheng.github.io` under the owner's GitHub account.
4. Initialize Git, commit the project (not `dist/`), push `main`.
5. Set **Settings → Pages → Build and deployment → Source = GitHub Actions**.
6. Confirm the workflow produces a green build and deploy; review the live URLs and metadata.
7. For a custom domain, add the CNAME, update `site.url`, rebuild, wait for DNS, and enforce HTTPS only when ready.

## Outputs

- `../../.github/workflows/pages.yml`
- `../../docs/deployment-guide.md`
- `docs/privacy-checklist.md` sign-off (when complete)
- `check.md`
- **Not yet produced:** a remote repository or public site. Those are owner-gated outputs.

## Check

Preparation passes when the workflow and instructions are present and valid, the release gate is documented, and the site is not published. Actual deployment requires the owner's explicit approval and a successful workflow run; record the URL and run ID here when it happens.

## Guardrails

- No GitHub repository, commit, push, or public release without explicit owner approval.
- Never upload the private source archive, `dist/` build folder, credentials, or unpublished material.
- Treat the future repository as public in its entirety (source, docs, history), not only the Pages artifact.
- Do not attempt to work around a rejected gate by another route.
- If a privacy incident occurs after publication, stop, remove the content, and follow the incident steps in the deployment guide.
