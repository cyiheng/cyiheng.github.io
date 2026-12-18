pass

# 01_content check

**Checked:** 18 December 2026. **Verdict:** pass for the approved public fact base. The owner's sign-off was obtained before publication.

## Evidence

- Every public fact in `data/profile.json`, `data/publications.json`, `data/projects.json`, and `data/teaching.json` has a source or an owner clarification in `docs/content-audit.md`.
- `data/publications.json` contains exactly **5 first-author** and **9 co-author** published records; no draft, under-review, or rejected paper is included. First-author records are ordered newest to oldest.
- BDFM uses the final published title, DOI `10.1109/TBME.2025.3637146`, and 2026 issue details. AgentQC is recorded as a 2026 MICCAI satellite-workshop paper with no DOI.
- The public fact base was revised at the owner's request: the research narrative now spans generative modelling, foundation models, 3D reconstruction/visualisation, and evaluation; honours/award entries are absent from `data/profile.json` and all generated pages; the hero name is 4.25rem maximum (3.2rem mobile); and the only illustrative asset is the owner-approved chibi from the public GitHub avatar.
- The private archive — CV, thesis, reports, grant applications, unpublished drafts, and images — was only read and remains outside the project. No file or image from it was copied.
- Omitted by the owner's instruction: the planned 2027 XJTLU module, collaboration details, unpublished projects, private contact data, the grant amount/grant number, and any CV PDF.
- `python scripts/validate.py` confirms the profile/publication/project/teaching shapes, the 5/9 counts, the single project, and the public-link inventory. The content-level check was rerun after the final content edits.
- Open review points (for example, the final public sign-off and future CV-PDF decision) are recorded in the content audit and privacy checklist, not presented as facts.

## Human gate

The owner read and approved `docs/privacy-checklist.md` before the initial publication on 18 December 2026. This automated check does not replace that gate; repeat the human review for any future content change.
