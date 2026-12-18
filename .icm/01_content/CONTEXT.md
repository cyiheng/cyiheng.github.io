# 01_content — approved academic fact base

## Purpose

Establish what may be said publicly about Yiheng Cao, where each fact came from, and what was excluded. This stage produces the structured content that the build uses.

## Inputs

- **Working (read-only, outside the repository):** the owner's private academic source archive — CV, deposited thesis, postdoctoral report, funded and rejected grant applications, accepted publication PDFs, and unpublished drafts. The absolute location is intentionally not recorded here; it is not part of the public repository.
- **Reference (approved scope and owner clarifications):** the Phase 3 proposal approved by the owner on 18 December 2026; the owner's answers on dates, affiliations, publications, contact links, project minimalism, and omitted material; and the owner's corrections of 18 December 2026 broadening the research narrative, removing recognition items, reducing the hero name, and approving the GitHub-avatar chibi for quick navigation.
- **Reference (public verification):** publisher/DOI records, HAL, MICCAI/ISBI/ICBBE/workshop pages, ORCID, Google Scholar, GitHub, and the XJTLU AIAT/AIHB pages.

## Process

1. Read the CV and relevant deposited documents read-only. Do not copy files or images.
2. Extract identity, education, appointments, research interests, teaching, service/funding, publications, and public contact links.
3. Prefer the most recent authoritative record when sources conflict (for example, final journal title/issue over an online-first entry; the owner's end date for the postdoc).
4. Include only published papers; verify every public link. Use HAL where no DOI exists.
5. Apply the approved scope: first-author list sorted newest-first; co-authors in a disclosure; minimal NSFC project (no grant amount or grant number); omit planned 2027 teaching and unapproved collaboration details; do not display honours or awards.
6. Record provenance, decisions, exclusions, and open review points in the content audit.
7. Run the data-level checks in `scripts/validate.py`; a human content review is a release gate.

## Outputs

- `../../data/profile.json` — identity, site URL, biography, research, education, appointments, links.
- `../../data/publications.json` — 5 first-author and 9 co-author records with public links.
- `../../data/projects.json` — one verified NSFC RFIS-I project, minimal public wording.
- `../../data/teaching.json` — delivered courses and current graduate co-mentoring.
- `../../docs/content-audit.md` — source trail, verification, inconsistency decisions, exclusions, and owner review points.
- `check.md` — stage verdict.

## Check

`check.md` must say `pass` only when every public fact is supported by a source and the data passes the validator. The owner's final sign-off was completed in `docs/privacy-checklist.md` before publication; repeat that human gate for any future public change.

## Guardrails

- Never invent a missing detail. Mark it unresolved in the audit rather than guessing.
- Do not publish telephone numbers, personal email, date of birth, nationality, home address, identification data, or family information.
- Do not publish unpublished drafts, theses, reports, grant applications, rejections, or internal figures.
- Do not publish a planned course, future appointment, unapproved collaborator, or unverified staff page.
- BDFM uses the final 2026 title and issue details. AgentQC is a 2026 MICCAI satellite workshop paper and has no DOI.
- Honours/award items are not part of the public data model; the owner asked for them to be removed. The one illustration is the owner's GitHub-avatar chibi, approved for quick navigation and not sourced from the private archive.
- The owner's confirmations in the approved plan are binding; unresolved items are listed in the audit.
