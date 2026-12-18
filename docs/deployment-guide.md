# GitHub Pages deployment guide

## Status

**Executed and live.** The site was built, validated, committed, pushed, and deployed with Yiheng Cao's approval on 18 December 2026.

- **Repository:** `https://github.com/cyiheng/cyiheng.github.io`
- **Public address:** `https://cyiheng.github.io/`
- **Initial commit:** `313c0fb` (`Initial academic website`)
- **Successful Pages workflow:** run `50278973671` on 18 December 2026
- **Live verification:** the home page and Publications page returned HTTP 200 after deployment.

Future releases still require the owner's approval, a passing build/validator, and the privacy review recorded in `docs/privacy-checklist.md`.

## 1. Review gates before publishing

Do not push until all of these are true:

1. `python scripts/build.py` has been run after the last content change.
2. `python scripts/validate.py` reports **PASS**.
3. The owner has reviewed `docs/content-audit.md`, `docs/privacy-checklist.md`, and every rendered page.
4. `docs/privacy-checklist.md` is signed off by the owner.
5. No file from the private source archive has been copied into this project.
6. The repository will be public, and the owner accepts that anything committed becomes publicly readable (and may be cached/archived by third parties).

## 2. What gets deployed

GitHub Pages serves the static files in `dist/`:

- the seven public pages (`index.html`, `pages/*.html`);
- `404.html`, `sitemap.xml`, `robots.txt`, and the empty `.nojekyll` marker;
- `assets/` and `downloads/`.

The engineering folder as a whole (`docs/`, `data/`, `templates/`, `scripts/`, `.icm/`, `.github/`, `README.md`) is in the source repository but is **not** needed to render the site and is **not** copied into `dist/`. GitHub Pages does not publish repository files outside the deployed artifact. That does not make the repository private: anyone can read the committed source, docs, and data. Treat all committed content as public.

`CNAME` is copied into `dist/` only if a CNAME file exists in the project root. None is included at initial publication.

## 3. Local verification

Run these from the project root. The repository contains commands and configuration only. The project does not require a Python package beyond the standard library.

```bash
python scripts/build.py
python scripts/validate.py
python scripts/build.py --output dist
```

The first command regenerates the committed HTML from `data/` and `templates/`. The second checks content, structure, internal links, required metadata, deployment files, and privacy rules. The third creates the minimal deployment folder.

To preview locally without a server framework:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000/`. On Windows, the Python launcher may be `py` rather than `python`; use whichever interpreter is installed. A simple server is enough because the site has no backend, no client-side routing, and no build-time API calls.

## 4. Create the repository (after approval)

1. Sign in to GitHub as `cyiheng`.
2. Create a **public** repository named **`cyiheng.github.io`**. Do not initialize it with a README, .gitignore, or license; the local project already has those, and an empty remote avoids a merge conflict on the first push.
3. On the local machine, open a terminal in the project root.
4. Initialize Git and make the first commit:

```bash
git init
git add .
git commit -m "Initial academic website"
git branch -M main
git remote add origin https://github.com/cyiheng/cyiheng.github.io.git
git push -u origin main
```

The user must be authenticated to GitHub for the push. If Git has no identity configured, set `user.name` and `user.email` first. Do not paste tokens or credentials into project files, issues, or the README.

If the remote repository was created with an initial commit, do not force-push. Fetch and merge first, or use an empty repository as described above. The site's `.gitignore` excludes `dist/` because the deployment workflow rebuilds it; do not commit `dist/` on the first push. The generated HTML, CSS, JS, data, docs, and assets **are** committed.

## 5. Enable GitHub Pages with Actions

The included workflow is `.github/workflows/pages.yml`. It runs on pushes to `main` and can also be started manually from the repository's **Actions** tab.

1. In the repository, open **Settings → Pages**.
2. Under **Build and deployment**, set **Source** to **GitHub Actions**.
3. Under **Actions**, confirm that the `Build and deploy academic website` workflow is allowed to run.
4. Push to `main` (or run the workflow manually).
5. The `build` job rebuilds, validates, and builds `dist/`; the `deploy` job uploads the artifact to Pages. When both jobs are green, the Pages URL appears in the deployment environment and in **Settings → Pages**.

If the repository has branch protection, allow the Pages deployment job to read the repository and write to the Pages service. The workflow requests only `contents: read`, `pages: write`, and `id-token: write`.

If the deploy step fails because Pages has not been enabled yet:

1. Go to **Settings → Pages** and choose **GitHub Actions** as the source.
2. Return to **Actions**, open the failed run, and choose **Re-run all jobs**.

The initial workflow may need that one-time settings step. After that, each push to `main` rebuilds and deploys automatically.

### Alternative: deploy directly from the branch

If maintenance without Actions is preferred, the generated site at the repository root is already deployable:

1. **Settings → Pages → Source → Deploy from a branch**.
2. Select `main` and the root folder (`/`).
3. Save and wait for Pages to publish.

This is simpler, but it publishes the repository's root files exactly as committed and does not run the build/validation workflow. Do not use both deployment modes at once. If branch deployment is chosen, either disable the workflow's deploy job or remove the workflow; the generated HTML at the root must still be rebuilt locally before each push.

## 6. Verify the deployed site

After the first successful deployment, visit `https://cyiheng.github.io/` and check:

- the Home, About, Research, Publications, Teaching, CV, and Contact pages;
- light and dark themes;
- navigation and the mobile menu at a narrow viewport;
- the co-author disclosure on Publications;
- the Publication and code links;
- the Contact links and the sitemap at `/sitemap.xml`;
- the canonical URL and social image in page source.

The site's validator checks internal links, metadata, and privacy before deployment. It does not check live third-party URLs, and it cannot replace a human visual and screen-reader check. After the initial deployment, the home and Publications pages were fetched successfully at the live URL. If a page returns 404, first confirm that Pages is enabled and the workflow deployment succeeded.

## 7. Updating the site later

1. Edit the canonical content in `data/*.json` and/or the page markup in `templates/`.
2. Run `python scripts/build.py`.
3. Run `python scripts/validate.py`.
4. Commit the changed data/template files and regenerated HTML.
5. Push to `main`. The workflow rebuilds and redeploys.

For a content-only change, updating `data/publications.json` is usually enough; generated publication markup is rebuilt from it. Do not edit hand-written generated pages such as `pages/publications.html` directly unless changing the template/build logic. See `docs/maintenance-guide.md` for the field-by-field guide.

## 8. Custom domain later

The current canonical URL is `https://cyiheng.github.io/`. To move to a custom domain, for example `www.yihengcao.com`:

1. In **Settings → Pages → Custom domain**, enter the domain and save.
2. Configure DNS at the registrar:
   - for `www.yihengcao.com`, create a `CNAME` record pointing to `cyiheng.github.io`;
   - for an apex domain such as `yihengcao.com`, create the GitHub Pages apex records (the four A records for `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, and `185.199.111.153`) and optionally a `www` CNAME.
3. Add a `CNAME` file in the project root containing the domain on one line, then rebuild so it is copied to `dist/`.
4. Update `site.url` in `data/profile.json` to the new canonical URL (for example `https://www.yihengcao.com/`), rebuild, and commit both the data and generated files.
5. Wait for GitHub to verify DNS, then enable **Enforce HTTPS** in Pages settings.
6. Recheck canonical tags, `sitemap.xml`, the Open Graph image URL, and both `www`/apex redirects. Submit the new URL in Google Search Console if search indexing matters.

Keep the GitHub Pages URL working during the transition. Do not include a CNAME file before DNS is ready; it could make the GitHub URL redirect to a domain that does not yet resolve.

## 9. pCloud assessment

pCloud's official help describes the Public Folder as a file-sharing/static-content feature that can host static HTML websites (a Premium/Business feature) and supports a custom `404.html`. That is enough for plain pages, but it is not the recommended primary host for this site:

- **No repository workflow:** pCloud is a shared folder, not a Git-to-site deployment pipeline. There is no build, validation, or review step tied to version control.
- **Shared-folder exposure risk:** every file placed in the Public Folder gets a direct link, and the Public Folder is a general file-sharing area. A single public project folder must be curated carefully so private or unrelated files never sit near the site.
- **Domain/TLS:** the official feature documentation describes the public-folder URL and custom 404 page, not a native custom-domain workflow. A custom domain would require an additional proxy/DNS layer, with more moving parts.
- **Caching and reliability:** a personal academic site benefits from GitHub's HTTPS, Pages CDN, change history, and issue/PR review. pCloud is optimized for storing and sharing files, not for long-term academic web publishing.

The architecture is portable: it is plain HTML/CSS/JS with relative local assets. If pCloud is ever required, upload the contents of `dist/` into a dedicated subfolder of the Public Folder and test navigation, 404 handling, custom-domain setup, and access control. Do not upload the project root, `data/`, `docs/`, `.github/`, `.icm/`, or any source material. Keep GitHub Pages as the default.

Official references:

- pCloud Public Folder help: <https://help.pcloud.com/article/public-folder>
- GitHub Pages documentation: <https://docs.github.com/en/pages>

## 10. Rollback and privacy incidents

- If a bad update is deployed, revert the offending commit on `main` and push; the workflow rebuilds the previous known-good content.
- If private material is ever committed, treat the push as a disclosure: remove it, rotate any exposed credentials or personal data where applicable, and use GitHub's history-rewrite/support process. A later deletion does not erase caches, forks, or archives.
- Never place the private source archive, unpublished drafts, grant applications, personal identification documents, or unapproved photographs in this repository.
- The privacy checklist is in `docs/privacy-checklist.md`.
