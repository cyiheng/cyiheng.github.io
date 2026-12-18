# Content audit and source trail

**Subject:** Yiheng Cao — academic website  
**Extraction and review date:** 18 December 2026  
**Repository:** this project (public-facing). The private source archive remains outside this repository and is not copied into it.

This audit records the sources behind the public content, the decisions made where documents disagreed, and the material deliberately kept private. No academic fact, publication, link, or credential was invented. Where a fact came from the user rather than a document, it is marked **user-confirmed**.

## 1. Source documents reviewed

The private source archive was read in place, read-only. The following source types were used:

| Source | What it supplied |
| --- | --- |
| Academic CV, `CV_20260622.pdf` (dated June 2026) | Name, education, appointments, teaching, research project descriptions, publication list, affiliation, and professional background |
| Doctoral thesis PDF (deposited manuscript, 2024; cover and title pages) | Thesis title, degree, institution, laboratory, defence year, and supervisors |
| Accepted NSFC RFIS-I application PDF | Full funded-project title, role, scheme, and funding period |
| 14 published paper PDFs (5 first-author, 9 co-authored) | Exact titles, author order, venues, volume/issue/page data, DOIs, HAL identifiers, and code links |
| Public XJTLU pages for AIAT and AIHB | Official names of the academy and research centre; no individual staff profile page was found |
| User confirmation (18 December 2026) | Current affiliation, public email, GitHub username, Google Scholar and ORCID links, date-display rules, grant display level, omissions, and the later content/design corrections |
| Owner's public GitHub avatar (`https://avatars.githubusercontent.com/u/36403449?v=4`) | Cropped, self-hosted chibi image used only for the quick-navigation control, on the owner's instruction |

Official pages consulted for affiliation context:

- AIAT: <https://www.xjtlu.edu.cn/en/study/departments/academy-of-artificial-intelligence-and-advanced-technology>
- AIHB: <https://www.xjtlu.edu.cn/en/school_post/academy-of-artificial-intelligence-and-advanced-technology/research-centres/ai-for-healthcare-and-biomedicine-research-centre>

The private source archive also contains the CV, thesis, postdoctoral report, grant applications, unpublished drafts, and internal figures. None of those files is copied into the website, and none of their private content is published. The website holds only a small number of generated/typographic assets plus the owner-approved GitHub-avatar chibi.

## 2. Extracted content and provenance

| Website content | Public value or rendering | Source and status |
| --- | --- | --- |
| Name | Yiheng Cao (曹毅恒) | CV; Chinese name supplied by the user |
| Current position | Assistant Professor | CV; user-confirmed |
| Institution | Xi'an Jiaotong-Liverpool University (XJTLU), Academy of Artificial Intelligence and Advanced Technology (AIAT) | CV; official AIAT page; user-confirmed |
| Centre membership | AI for Intelligent Healthcare and Biomedicine (AIHB) Research Centre | User-confirmed; official AIHB centre page. No individual staff page was located |
| Location | Suzhou, China | CV and XJTLU information |
| Current appointment start | November 2026 | User-directed date display; only month and year are shown |
| Public email | yiheng.cao@xjtlu.edu.cn | User-confirmed. The CV's personal email is not published |
| GitHub | github.com/cyiheng | User-confirmed |
| Google Scholar | Citation profile URL as supplied | User-confirmed |
| ORCID | 0009-0001-5271-0894 | User-confirmed; also present on published papers |
| Short biography and research narrative | Website `index.html`, `pages/about.html`, and `pages/research.html` | Written from the CV's project descriptions, the thesis title, and the published papers; reviewed against the sources. No new credentials or claims were added |
| Research interests and directions | Five interests; three research directions | Distilled from the CV's postdoctoral/PhD project descriptions, thesis, and publications. Broadened at the owner's request to cover generative modelling, foundation models, 3D/4D reconstruction and visualisation, and evaluation. Presented as research focus, not as separate projects |
| Education | PhD (2020–2024); Engineer–Master's programme (2014–2020); BJTU exchange (2018–2019); Nanyang Polytechnic exchange (May–August 2018) | CV; thesis cover. ESIEE and the integrated programme are shown as one education entry, as approved |
| Appointments | XJTLU (November 2026–Present); SIBET/CAS (January 2025–October 2026); Maye Enterprise (December 2023–October 2024); Sun Yat-sen University Clinical Trials Unit (July–December 2019) | CV; current XJTLU role user-confirmed. SIBET end date follows the confirmed profile rather than the CV's “Now” |
| Research funding | PI, NSFC RFIS-I, 2026–2027; full project title shown | CV and accepted RFIS-I application. Display intentionally minimal; grant number and amount are not published |
| Teaching | UBO algorithms/programming (64 h, 2022–2023); ENIB operational research (32 h, 2022–2023); SIBET master's/PhD co-mentoring (2025–Present) | CV. Only delivered/confirmed teaching is shown. The planned 2027 XJTLU module was omitted at the user's request |
| Publications | 5 first-author and 9 co-authored published works | CV + each paper PDF + Crossref/DOI metadata. See Section 3 |
| Photograph | None | No approved professional photograph was provided. The site uses no portrait or unapproved image |
| Chibi quick-navigation image | Owner's public GitHub avatar, cropped to 320×205 and self-hosted | Owner instruction, 18 December 2026. Not from the private source archive; used only for page navigation |
| Downloadable CV | None | The private CV was not approved for public download, and no public CV PDF was created |
| Research collaborations | Omitted | User instruction. Published co-authors remain visible in publication citations |
| Planned teaching | Omitted | User instruction |
| Unpublished projects and drafts | Omitted | Only published outputs and the funded grant are public |

### Narrative wording

The biography, research statement, and research-direction descriptions are editorial summaries of the source material. They do not claim a new degree, prize, appointment, grant, or collaboration. The thesis title is shown in French with an English translation; the translation is labelled as such in the data.

## 3. Publication record

The website's `data/publications.json` contains full author lists, titles, venues, dates, author order, external links, and article-level notes. The table below records the public metadata and the verification source for each item. Items are sorted newest to oldest within the first-author and co-author groups.

### 3.1 First-author publications (5)

| # | Title | Venue / type | Year | Public record | Source and verification |
| --- | --- | --- | --- | --- | --- |
| 1 | Anatomy-Guided Residual Motion Diffusion for Controllable 4D Cardiac MRI Synthesis | MICCAI 2026 · conference paper | 2026 | [DOI 10.1007/978-3-032-38189-7_2](https://doi.org/10.1007/978-3-032-38189-7_2); [open-access paper](https://papers.miccai.org/miccai-2026/0060-Paper3003.html); [code](https://github.com/cyiheng/4DCardiacMRISynthesis) | Paper PDF; CV; Crossref/DOI record for MICCAI 2026 |
| 2 | Temporally Consistent and Controllable Video Generation of 2D Cine CMR via Latent Space Motion Modeling | IEEE ISBI 2026 · conference paper | 2026 | [DOI 10.1109/ISBI61048.2026.11515893](https://doi.org/10.1109/ISBI61048.2026.11515893); [HAL](https://hal.science/hal-05558722v1); [code](https://github.com/cyiheng/TextToCine2DMRI) | Paper PDF; CV; Crossref/DOI record; HAL record |
| 3 | CT respiratory motion synthesis using joint supervised and adversarial learning | Physics in Medicine & Biology · journal article | 2024 | [DOI 10.1088/1361-6560/ad388a](https://doi.org/10.1088/1361-6560/ad388a); [code](https://github.com/cyiheng/Dynagan) | Paper PDF; CV; Crossref/DOI record |
| 4 | Patient-specific 4DCT respiratory motion synthesis using tumor-aware GANs | IEEE NSS/MIC 2022 · conference paper | 2022 | [HAL hal-03811270](https://hal.science/hal-03811270v1) | Paper PDF; CV; HAL record. No DOI was found by web search |
| 5 | Image and volume conditioning for respiratory motion synthesis using GANs | IEEE NSS/MIC 2021 · conference paper | 2021 | [HAL hal-03658055](https://hal.science/hal-03658055v1) | Paper PDF; CV; HAL record. No DOI was found by web search |

### 3.2 Co-authored publications (9)

| # | Title | Venue / type | Year | Public record | Source and verification |
| --- | --- | --- | --- | --- | --- |
| 1 | AgentQC: Policy-Constrained Agentic Assessment of Task-Aware Reliability in Medical Imaging Datasets | MICCAI 2026 Satellite Events — Workshops and Challenges · conference paper | 2026 | [Official workshop page](https://papers.miccai.org/miccai-2026-sat/MedAgent_028.html); [OpenReview](https://openreview.net/forum?id=kXMPfs8X8q) | Paper PDF; official MICCAI satellite page. No DOI was assigned at extraction |
| 2 | BDFM: Foundation Model for Segmentation and Classification Tasks of Brain Diseases | IEEE Transactions on Biomedical Engineering · journal article | 2026 | [DOI 10.1109/TBME.2025.3637146](https://doi.org/10.1109/TBME.2025.3637146); [code](https://github.com/zzzjjj98/BDFM) | Paper PDF; CV; Crossref/DOI record; XJTLU research portal record. Final published title and issue year are used |
| 3 | Compact and Physics-Aware 3D Gaussian Splatting for Medical Imaging | ICBBE 2026 · conference paper | 2026 | [DOI 10.1145/3822183.3822197](https://doi.org/10.1145/3822183.3822197) | Paper PDF; CV; Crossref/DOI record |
| 4 | Real-time Neural Denoising for Volume Rendering Using Dual-Input Feature Fusion Network | Computer Graphics Forum · journal article | 2025 | [DOI 10.1111/cgf.70276](https://doi.org/10.1111/cgf.70276) | Paper PDF; CV; journal metadata |
| 5 | Efficient Multi-Material Volume Rendering for Realistic Visualization with Complex Transfer Functions | Journal of Imaging · journal article | 2025 | [DOI 10.3390/jimaging11060193](https://doi.org/10.3390/jimaging11060193) | Paper PDF; CV; journal metadata |
| 6 | Clinical impact and quality of randomized controlled trials involving interventions evaluating artificial intelligence prediction tools: a systematic review | npj Digital Medicine · journal article | 2021 | [DOI 10.1038/s41746-021-00524-2](https://doi.org/10.1038/s41746-021-00524-2) | Paper PDF; CV; journal metadata |
| 7 | Radiomics using CT images for preoperative prediction of futile resection in intrahepatic cholangiocarcinoma | European Radiology · journal article | 2021 | [DOI 10.1007/s00330-020-07250-5](https://doi.org/10.1007/s00330-020-07250-5) | Paper PDF; CV; journal metadata |
| 8 | Optimizing the study design of clinical trials to identify the efficacy of artificial intelligence tools in clinical practices | EClinicalMedicine · journal article | 2019 | [DOI 10.1016/j.eclinm.2019.09.016](https://doi.org/10.1016/j.eclinm.2019.09.016) | Paper PDF; CV; journal metadata |
| 9 | Lack of evidence and criteria to evaluate artificial intelligence and radiomics tools to be implemented in clinical settings | European Journal of Nuclear Medicine and Molecular Imaging · journal article | 2019 | [DOI 10.1007/s00259-019-04493-3](https://doi.org/10.1007/s00259-019-04493-3) | Paper PDF; CV; journal metadata |

Author order, including ORCID identifiers where available, is recorded in `data/publications.json` from the user's papers and CV. Author lists were not reconstructed from memory or external profiles. Code links are included only where the paper or accompanying record supplies them.

## 4. Inconsistencies and decisions

| Issue | Conflicting evidence | Decision |
| --- | --- | --- |
| BDFM title and year | The CV lists a 2025 version with a shorter title; the published IEEE record gives the final title and a July 2026 issue (online November 2025) | Use the final published title, “BDFM: Foundation Model for Segmentation and Classification Tasks of Brain Diseases,” and year 2026. This follows the published version over the CV's earlier wording |
| SIBET end date | The June 2026 CV says “2025.01–Now”; the confirmed profile and the XJTLU start imply an October 2026 end | Show January 2025–October 2026, with the XJTLU appointment beginning November 2026. Only month/year are shown |
| AIHB membership | The CV names AIAT but not AIHB; the official AIHB centre page describes the centre but no individual staff page was found | Include AIHB membership as user-confirmed, referencing the official centre page. Do not link to an unverified personal staff page |
| Co-author AgentQC venue | The paper sits in the user's co-author folder; it is not in the CV's publication list | Include it as a 2026 MICCAI satellite/workshop paper because the official satellite-events page and OpenReview record are public. No DOI is invented |
| NSS/MIC DOIs | These are conference author versions with HAL records | Use HAL links. No DOI was found for either entry |
| Research remit | The initial build foregrounded 4D/dynamic medical imaging; the owner asked for the site to reflect wider interests | Broaden the public narrative using the published co-authored work (foundation model, 3D Gaussian splatting, volume rendering, clinical evaluation) and the owner's stated openness to other topics. No new research claim was added |
| Displayed recognition | An earlier public version included a recognition item | Removed at the owner's request. The public data model no longer has an awards array and no recognition item is rendered |
| Google Scholar suffix | User supplied a URL ending `&hl=fr` | Keep the supplied URL; it resolves to the same profile |
| Teaching scope | The CV includes two 2022–2023 courses and 2025–present co-mentoring; a planned 2027 XJTLU module was later mentioned | Show only the CV's delivered teaching and co-mentoring. Omit the planned module |
| Maye Enterprise | The CV lists a single robotics-research period | Keep it as one experience, as approved |
| ESIEE programme | The CV presents a long integrated engineering programme | Keep it as one education entry, with the programme length, as approved |

## 5. Deliberately excluded material

The following was not published:

- the CV PDF, thesis PDF, postdoctoral report, and grant applications;
- rejected grant applications and unsuccessful proposals;
- unpublished manuscripts, drafts, figures, and work under review;
- research collaborations and collaborator details that the user asked to omit;
- the planned 2027 XJTLU teaching module;
- private telephone numbers, date of birth, personal email, nationality/citizenship, home address, and other identifying details found in the CV;
- unapproved photographs, internal images, and source-document metadata (the one approved illustration is the owner's GitHub-avatar chibi);
- any external analytics, tracking, or third-party scripts.

The project validator is configured to block common document/archive formats and scans the public text for unexpected email addresses, mobile-number patterns, and local absolute paths.

## 6. Review points and publication record

1. The owner approved publication on 18 December 2026. The public email, current role, and profile links are based on owner-confirmed information.
2. No approved professional photograph or public CV PDF is present. The chibi avatar is approved only as a quick-navigation illustration, not as a portrait. A later portrait or CV addition needs explicit approval and a copyright/privacy check.
3. No individual XJTLU staff profile was found. AIAT and AIHB official pages are the affiliation references.
4. External links were checked against DOI/publisher records and web search. A direct browser/network link crawl was not available in this environment; the shell's outbound connection failed. The live home and Publications pages were fetched successfully on 18 December 2026; a full link click-through by the owner remains useful.
5. The reduced hero name and the chibi quick-navigation menu were approved for the initial publication. The environment could not launch a headless browser, so no screenshot-based visual review was recorded; future layout changes should get a browser review.
6. Published on 18 December 2026 at `https://cyiheng.github.io/` from `https://github.com/cyiheng/cyiheng.github.io`. The successful Pages workflow was run `50278973671`.

## 7. Source-handling note

The public website project contains no copy of the private source folder. The content audit records filenames and public URLs only, not private contact details or local filesystem paths. The chibi image comes from the owner's public GitHub profile, not from the private archive. For the privacy sign-off, see [`privacy-checklist.md`](privacy-checklist.md).
