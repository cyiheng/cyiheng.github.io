# 03_qa — quality, accessibility, privacy, and readiness checks

## Purpose

Verify that the generated site is internally coherent, accessible within static limits, privacy-safe, and ready for deployment. Record limitations as honestly as results.

## Inputs

- Built pages and assets at the project root.
- `../../data/` and `../../templates/`.
- `../../scripts/validate.py` and `../../scripts/build.py`.
- `../../docs/content-audit.md`, `../../docs/privacy-checklist.md`, `../../docs/deployment-guide.md`.
- Contrast pair calculations from the theme tokens.

## Process

1. Rebuild with `python scripts/build.py`.
2. Run `python scripts/validate.py`.
3. Inspect representative rendered pages at multiple viewport sizes and in both themes (manual review); verify keyboard navigation, skip link, theme toggle, mobile menu, co-author disclosure, and print view.
4. Verify all changed external links against DOI/HAL/publisher/workshop records.
5. Scan for private data and confirm no source documents, unapproved images, or local paths are present.
6. Record any automated or environmental limitation rather than overstating coverage.
7. Fix and re-run until pass; if a check fails and cannot be fixed in scope, record the blocker.

## Outputs

- `check.md` with the pass/fail verdict and evidence.
- Any required fixes to templates, data, styles, scripts, or docs.
- QA limitation notes (headless browser unavailable; manual browser review not performed; the owner accepted static QA and approved publication on 18 December 2026).

## Check

A stage passes when the validator returns **PASS**, internal links resolve, required metadata and deployment files are present, privacy guardrails pass, and no unresolved contradiction remains. The owner accepted static QA and approved publication on 18 December 2026; a real-browser keyboard/visual check was not completed and remains a recommended follow-up, not a claimed test.

## Guardrails

- Do not claim visual, mobile, or screen-reader testing that did not happen.
- Do not silence validator errors; fix them or record a specific, human-reviewable exception.
- Do not add dependencies to make a test pass.
- The validator's privacy scan is a guard, not the complete privacy review. The owner signed the release checklist before publication; repeat that human gate for any future public change.
