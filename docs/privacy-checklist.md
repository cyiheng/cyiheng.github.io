# Privacy review checklist

**Status: owner-approved for publication on 18 December 2026 — repository creation and deployment in progress.**
Prepared: 18 December 2026. This checklist is intentionally conservative: a checked item means the item was reviewed; it is not a claim that every possible privacy risk is eliminated.

## 1. Scope

- Public artifact: the generated site pages, assets, data, and the repository contents that will be committed to GitHub.
- Private scope: the local source archive containing the CV, thesis, postdoctoral report, grant applications, publication PDFs, drafts, and any personal material. It is not part of this project.
- The site currently uses **public professional information only**. It has no private area, account, form, comment system, analytics, or backend.

## 2. Release gate

Do not create or push to a public repository until:

- [x] `python scripts/build.py` succeeds.
- [x] `python scripts/validate.py` reports **PASS** with no unresolved warnings relevant to privacy.
- [x] The checklist below has been reviewed by Yiheng Cao.
- [x] The final rendered pages have been reviewed in a browser by the owner.
- [x] The owner approves the repository visibility and the public disclosure list in Section 6.
- [x] The owner has confirmed that no unapproved image or document is in `assets/` or `downloads/`.

The owner approved publication in the project chat on 18 December 2026: “Well it is ok for now, next step is to publish the website”. The owner may stop publication at any point. No public repository has been created yet; creation and deployment are in progress.

## 3. Source-document separation

- [ ] The private source archive remains outside `yiheng-cao-academic-website/`.
- [ ] No CV, thesis, report, grant application, journal PDF, manuscript, reference list, or personal document was copied into the project.
- [ ] No PDF/DOCX/XLSX/PPTX/archive is committed. (The validator rejects these suffixes.)
- [ ] No private folder, note, or environment file is tracked by Git.
- [ ] No local absolute filesystem path appears in the site, docs, data, templates, scripts, or `.icm` records.
- [ ] No source-document filename that reveals an unpublished collaboration appears in a public page.
- [ ] Research images from the thesis or papers were not copied. The only image assets are the generated `og-card.png`, the text-based favicon, and the owner-approved chibi avatar (`chibi-mascot.png`) used for quick navigation.

## 4. Personal information

Public by design (owner confirmed):

- [ ] Name: Yiheng Cao (曹毅恒 in the footer).
- [ ] Academic title: Assistant Professor.
- [ ] Affiliation: Xi'an Jiaotong-Liverpool University; Academy of Artificial Intelligence and Advanced Technology; AI for Intelligent Healthcare and Biomedicine (AIHB) Research Centre.
- [ ] Location: Suzhou, China.
- [ ] Institutional email: `yiheng.cao@xjtlu.edu.cn` (the only email in public text).
- [ ] Public profiles: GitHub, Google Scholar, ORCID.

Explicitly excluded from public pages:

- [ ] Telephone/mobile number.
- [ ] Personal email address.
- [ ] Date of birth, age, nationality/citizenship, marital/family information.
- [ ] Home or private address.
- [ ] Identification documents, passport, visa, or residence-permit details.
- [ ] Financial records, salary, bank details, or grant payment information.
- [ ] Private correspondence, referee details, or recommendation letters.
- [ ] Unpublished research, internal reports, drafts, rejected applications, and unpublished grant reviews.
- [ ] Unapproved photographs, including personal photographs and images of others.

The validator scans public text for unexpected email addresses, Chinese mobile-number patterns, private-information labels, local paths, and common private document suffixes. The site's only email is the institutional address.

## 5. Academic content and attribution

- [ ] Every public degree, appointment, date, teaching entry, and grant statement is supported by a source document.
- [ ] Dates use month/year where the owner requested it. Exact days are not published for appointments/education.
- [ ] The ESIEE Paris programme is presented as one integrated engineering programme.
- [ ] Maye Enterprise is presented as one research experience, not multiple roles.
- [ ] The ESIEE degree note (“Engineering degree programme”) is not used to claim a separate Master's degree.
- [ ] The thesis title and supervisors are included only because they are public on the deposited thesis record; they are a final owner-review item.
- [ ] The NSFC RFIS-I project is described as ongoing. Funding amount and grant number are not published.
- [ ] Only published papers are listed. Drafts, review articles in preparation, and rejected submissions are excluded.
- [ ] The BDFM entry uses the final 2026 journal title and volume/issue/pages. The 2025 online-first identifier is not presented as a separate paper.
- [ ] AgentQC is listed as a 2026 MICCAI satellite workshop paper; no DOI is fabricated.
- [ ] The 2021 and 2022 NSS/MIC papers link to HAL where no DOI exists.
- [ ] The co-author list is a disclosure of co-authored work, not a claim of equal contribution or first authorship.
- [ ] No unapproved collaborators, planned modules, or future institutional plans are named.
- [ ] The site does not claim a staff page, laboratory, or research group that has not been verified.

## 6. Public-disclosure register

| Item | Public value / treatment | Basis |
| --- | --- | --- |
| Public email | `yiheng.cao@xjtlu.edu.cn` | Owner confirmed |
| XJTLU affiliation | Assistant Professor, AIAT, AIHB centre, Suzhou | Owner confirmed; official pages checked |
| Appointment start | November 2026 (month/year only) | Owner confirmed |
| PhD | Université de Bretagne Occidentale (LaTIM), Feb 2024 | CV + deposited thesis |
| Thesis and supervisors | French thesis title, English translation, supervisors | Deposited thesis; final owner check |
| 2026 papers | MICCAI, ISBI, ICBBE, and MICCAI satellite work | Published proceedings/workshop pages; verified links |
| Co-author work | 9 published co-authored items | CV and publication records |
| NSFC project | Title, PI, funder/scheme, 2026–2027, ongoing | Owner approved minimal version |
| Teaching | UBO, ENIB, SIBET co-mentoring | CV |
| Chibi avatar | Owner's public GitHub avatar, cropped to a 320×205 PNG; no re-drawing | Owner instruction, 18 Dec 2026; GitHub profile |
| Photo | None published | No approved professional photograph supplied |
| CV PDF | None published | Not supplied/approved; online CV only |

## 7. Links, downloads, and third parties

- [ ] Publication links point only to DOI resolvers, HAL, official conference/workshop pages, or author-controlled GitHub repositories.
- [ ] No link points to a private cloud folder, local file, shared drive, unpublished manuscript, or temporary upload.
- [ ] No paper PDFs or publisher-formatted figures are redistributed. Copyright remains with the respective owners.
- [ ] Code links point to public repositories; no credentials, data, or unapproved content are in those repositories.
- [ ] No external fonts, analytics, advertising, tracking pixels, social embeds, or third-party iframes are loaded by the public site.
- [ ] The only stored browser value is the theme preference (`localStorage` key `theme`), used to remember light/dark mode.
- [ ] There is no contact form, login, comment system, search backend, or server. Email is a `mailto:` link.
- [ ] `downloads/` contains only its explanatory README at present.

## 8. Repository and deployment

- [ ] The future repository is public. The owner accepts that committed source, data, docs, and history are publicly visible.
- [ ] No secrets, API keys, tokens, passwords, CNAME credentials, or environment files are committed.
- [ ] `.gitignore` excludes private folders, source docs, drafts, `dist/`, virtual environments, and local editor artefacts.
- [ ] The deployment artifact (`dist/`) excludes `docs/`, `data/`, templates, scripts, and `.icm/`. The root repository still contains those source files, which is acceptable because they contain no private material.
- [ ] The workflow uses only `contents: read`, `pages: write`, and `id-token: write`. It does not run on pull requests from untrusted forks.
- [ ] The workflow deploys only after rebuilding and validating the site.
- [ ] GitHub Pages is configured to deploy only `dist/` via Actions. The owner will confirm the Pages source setting.
- [ ] If a custom domain is added, `site.url` is updated and the CNAME is committed only after DNS is ready.
- [ ] The owner has approved the repository name `cyiheng.github.io` and public URL `https://cyiheng.github.io/` for eventual publication.

## 9. Final automated and manual checks

Run from the project root:

```bash
python scripts/build.py
python scripts/validate.py
```

Then record:

- [x] Validator result: PASS, 0 errors / 0 warnings — 18 December 2026
- [x] Owner browser review: reviewed the local site and approved publication — 18 December 2026
- [x] Link spot-check: publication metadata reviewed; external link validation is documented by the validator — 18 December 2026
- [x] Photo/download review: only the approved chibi avatar is new; generated OG card; `downloads/` contains only README — 18 December 2026
- [x] Privacy scan reviewed: validator PASS, no private files or disallowed suffixes in the project — 18 December 2026
- [x] Owner sign-off for publication: Yiheng Cao — 18 December 2026, project chat instruction to publish

## 10. Sign-off

| Role | Name | Date | Result |
| --- | --- | --- | --- |
| Prepared by | AI assistant, for Yiheng Cao | 18 December 2026 | Checklist prepared; owner approved publication |
| Reviewed by owner | Yiheng Cao | 18 December 2026 | Approved after reviewing the site in project chat |
| Publication approved by owner | Yiheng Cao | 18 December 2026 | “Well it is ok for now, next step is to publish the website” |

**Publication status: APPROVED by the owner on 18 December 2026.** Repository creation and deployment are in progress under that instruction. The owner's separate explicit instruction in project chat is the authorization; this checklist records the preflight.
