# Privacy review checklist

**Status: approved by the owner and published on 18 December 2026.**
Prepared: 18 December 2026. This checklist is intentionally conservative: a checked item means the item was reviewed; it is not a claim that every possible privacy risk is eliminated.

## 1. Scope

- Public artifact: the generated site pages, assets, data, and the repository contents committed to GitHub.
- Private scope: the local source archive containing the CV, thesis, postdoctoral report, grant applications, publication PDFs, drafts, and any personal material. It is not part of this project.
- The site currently uses **public professional information only**. It has no private area, account, form, comment system, analytics, or backend.

## 2. Release gate

The initial public release was gated on:

- [x] `python scripts/build.py` succeeds.
- [x] `python scripts/validate.py` reports **PASS** with no unresolved warnings relevant to privacy.
- [x] The checklist below has been reviewed by Yiheng Cao.
- [x] The owner reviewed the rendered site and approved publication.
- [x] The owner approves the repository visibility and the public disclosure list in Section 6.
- [x] The owner has confirmed that no unapproved image or document is in `assets/` or `downloads/`.

The owner approved publication in the project chat on 18 December 2026: “Well it is ok for now, next step is to publish the website”. The owner may stop publication at any point. The public repository was created and the site was published at `https://cyiheng.github.io/` on 18 December 2026.

## 3. Source-document separation

- [x] The private source archive remains outside `yiheng-cao-academic-website/`.
- [x] No CV, thesis, report, grant application, journal PDF, manuscript, reference list, or personal document was copied into the project.
- [x] No PDF/DOCX/XLSX/PPTX/archive is committed. (The validator rejects these suffixes.)
- [x] No private folder, note, or environment file is tracked by Git.
- [x] No local absolute filesystem path appears in the site, docs, data, templates, scripts, or `.icm` records.
- [x] No source-document filename that reveals an unpublished collaboration appears in a public page.
- [x] Research images from the thesis or papers were not copied. The only image assets are the generated `og-card.png`, the text-based favicon, and the owner-approved chibi avatar (`chibi-mascot.png`) used for quick navigation.

## 4. Personal information

Public by design (owner confirmed):

- [x] Name: Yiheng Cao (曹毅恒 in the footer).
- [x] Academic title: Assistant Professor.
- [x] Affiliation: Xi'an Jiaotong-Liverpool University; Academy of Artificial Intelligence and Advanced Technology; AI for Intelligent Healthcare and Biomedicine (AIHB) Research Centre.
- [x] Location: Suzhou, China.
- [x] Institutional email: `yiheng.cao@xjtlu.edu.cn` (the only email in public text).
- [x] Public profiles: GitHub, Google Scholar, ORCID.

Explicitly excluded from public pages:

- [x] Telephone/mobile number.
- [x] Personal email address.
- [x] Date of birth, age, nationality/citizenship, marital/family information.
- [x] Home or private address.
- [x] Identification documents, passport, visa, or residence-permit details.
- [x] Financial records, salary, bank details, or grant payment information.
- [x] Private correspondence, referee details, or recommendation letters.
- [x] Unpublished research, internal reports, drafts, rejected applications, and unpublished grant reviews.
- [x] Unapproved photographs, including personal photographs and images of others.

The validator scans public text for unexpected email addresses, Chinese mobile-number patterns, private-information labels, local paths, and common private document suffixes. The site's only email is the institutional address.

## 5. Academic content and attribution

- [x] Every public degree, appointment, date, teaching entry, and grant statement is supported by a source document.
- [x] Dates use month/year where the owner requested it. Exact days are not published for appointments/education.
- [x] The ESIEE Paris programme is presented as one integrated engineering programme.
- [x] Maye Enterprise is presented as one research experience, not multiple roles.
- [x] The ESIEE degree note (“Engineering degree programme”) is not used to claim a separate Master's degree.
- [x] The thesis title and supervisors are included only because they are public on the deposited thesis record; they are a final owner-review item.
- [x] The NSFC RFIS-I project is described as ongoing. Funding amount and grant number are not published.
- [x] Only published papers are listed. Drafts, review articles in preparation, and rejected submissions are excluded.
- [x] The BDFM entry uses the final 2026 journal title and volume/issue/pages. The 2025 online-first identifier is not presented as a separate paper.
- [x] AgentQC is listed as a 2026 MICCAI satellite workshop paper; no DOI is fabricated.
- [x] The 2021 and 2022 NSS/MIC papers link to HAL where no DOI exists.
- [x] The co-author list is a disclosure of co-authored work, not a claim of equal contribution or first authorship.
- [x] No unapproved collaborators, planned modules, or future institutional plans are named.
- [x] The site does not claim a staff page, laboratory, or research group that has not been verified.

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

- [x] Publication links point only to DOI resolvers, HAL, official conference/workshop pages, or author-controlled GitHub repositories.
- [x] No link points to a private cloud folder, local file, shared drive, unpublished manuscript, or temporary upload.
- [x] No paper PDFs or publisher-formatted figures are redistributed. Copyright remains with the respective owners.
- [x] Code links point to public repositories; no credentials, data, or unapproved content are in those repositories.
- [x] No external fonts, analytics, advertising, tracking pixels, social embeds, or third-party iframes are loaded by the public site.
- [x] The only stored browser value is the theme preference (`localStorage` key `theme`), used to remember light/dark mode.
- [x] There is no contact form, login, comment system, search backend, or server. Email is a `mailto:` link.
- [x] `downloads/` contains only its explanatory README at present.

## 8. Repository and deployment

- [x] The repository is public. The owner accepts that committed source, data, docs, and history are publicly visible.
- [x] No secrets, API keys, tokens, passwords, CNAME credentials, or environment files are committed.
- [x] `.gitignore` excludes private folders, source docs, drafts, `dist/`, virtual environments, and local editor artefacts.
- [x] The deployment artifact (`dist/`) excludes `docs/`, `data/`, templates, scripts, and `.icm/`. The root repository still contains those source files, which is acceptable because they contain no private material.
- [x] The workflow uses only `contents: read`, `pages: write`, and `id-token: write`. It does not run on pull requests from untrusted forks.
- [x] The workflow deploys only after rebuilding and validating the site.
- [x] GitHub Pages is configured to deploy only `dist/` via Actions (`build_type: workflow`), verified through the GitHub Pages API.
- [x] If a custom domain is added, `site.url` is updated and the CNAME is committed only after DNS is ready.
- [x] The owner has approved the repository name `cyiheng.github.io` and public URL `https://cyiheng.github.io/` for publication.

## 9. Final automated and manual checks

Run from the project root:

```bash
python scripts/build.py
python scripts/validate.py
```

Then record:

- [x] Validator result: PASS, 0 errors / 0 warnings — 18 December 2026
- [x] Owner review: reviewed the site and approved publication — 18 December 2026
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

**Publication status: PUBLISHED on 18 December 2026.** The owner's explicit instruction in project chat authorized the release. Repository: `https://github.com/cyiheng/cyiheng.github.io`; live site: `https://cyiheng.github.io/`; successful Pages workflow: run `50278973671`.
