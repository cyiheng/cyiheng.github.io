#!/usr/bin/env python3
"""Build the static academic website from data/*.json and templates/*.html.

The generated pages are plain HTML. No third-party Python packages are needed.
Run from the project root:

    python scripts/build.py
    python scripts/build.py --output dist
"""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "templates"
DATA = ROOT / "data"

PROFILE: dict = {}
PUBLICATIONS: dict = {}
PROJECTS: dict = {}
TEACHING: dict = {}

NAV = [
    ("home", "Home", "index.html"),
    ("about", "About", "pages/about.html"),
    ("research", "Research", "pages/research.html"),
    ("publications", "Publications", "pages/publications.html"),
    ("teaching", "Teaching", "pages/teaching.html"),
    ("cv", "CV", "pages/cv.html"),
    ("contact", "Contact", "pages/contact.html"),
]

TYPE_LABELS = {
    "journal": "Journal article",
    "conference": "Conference paper",
}


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def load_json(name: str) -> dict:
    with (DATA / name).open(encoding="utf-8") as handle:
        return json.load(handle)


def render_template(name: str, context: dict[str, str]) -> str:
    """Render a tiny {{placeholder}} template, failing loudly on a missing key."""
    text = (TEMPLATES / name).read_text(encoding="utf-8")

    def replace(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in context:
            raise KeyError(f"Template {name!r} needs a value for {{{{{key}}}}}")
        return str(context[key])

    text = re.sub(r"\{\{\s*([A-Za-z_][A-Za-z0-9_]*)\s*\}\}", replace, text)
    if "{{" in text or "}}" in text:
        raise ValueError(f"Unresolved placeholder in template {name!r}")
    return text


def period(start: str, end: str) -> str:
    if start and end:
        return f"{esc(start)} – {esc(end)}"
    if start:
        return esc(start)
    return esc(end)


def type_label(kind: str) -> str:
    return TYPE_LABELS.get(kind, kind.replace("_", " ").title())


def site_url() -> str:
    return str(PROFILE["site"]["url"]).rstrip("/") + "/"


def canonical(path: str) -> str:
    clean = path.lstrip("/")
    if clean in ("", "index.html"):
        return site_url()
    return site_url() + clean


def profile_urls() -> list[dict]:
    return list(PROFILE.get("links", []))


def text_link(label: str, url: str, aria_label: str | None = None) -> str:
    aria = f' aria-label="{esc(aria_label)}"' if aria_label else ""
    return (
        f'<a class="text-link" href="{esc(url)}"{aria}>'
        f'{esc(label)}<span class="link-arrow" aria-hidden="true">↗</span></a>'
    )


def chip_link(label: str, url: str, aria_label: str | None = None) -> str:
    aria = f' aria-label="{esc(aria_label)}"' if aria_label else ""
    return (
        f'<a class="link-chip" href="{esc(url)}"{aria}>'
        f'{esc(label)}<span class="link-arrow" aria-hidden="true">↗</span></a>'
    )


# ---------------------------------------------------------------------------
# Layout
# ---------------------------------------------------------------------------


def build_header(prefix: str, active: str) -> str:
    items = []
    for key, label, path in NAV:
        current = ' aria-current="page"' if key == active else ""
        items.append(
            f'<li><a class="nav-link" href="{esc(prefix + path)}"{current}>{esc(label)}</a></li>'
        )
    nav_items = "".join(items)

    return f"""<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="{esc(prefix)}index.html" aria-label="Yiheng Cao — home">
      <span class="brand-mark" aria-hidden="true">YC</span>
      <span class="brand-text">
        <span class="brand-name">{esc(PROFILE["name"])}</span>
        <span class="brand-role">{esc(PROFILE["position"])}</span>
      </span>
    </a>
    <nav class="site-nav" id="site-nav" aria-label="Primary">
      <ul>{nav_items}</ul>
    </nav>
    <div class="header-tools">
      <button class="icon-button theme-toggle" type="button" aria-label="Switch to dark theme" title="Switch to dark theme">
        <svg class="theme-icon theme-icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true">
          <circle cx="12" cy="12" r="4"></circle>
          <path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41"></path>
        </svg>
        <svg class="theme-icon theme-icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" aria-hidden="true">
          <path d="M20.5 14.4A8.5 8.5 0 0 1 9.6 3.5 8.5 8.5 0 1 0 20.5 14.4Z"></path>
        </svg>
      </button>
      <button class="icon-button nav-toggle" type="button" aria-controls="site-nav" aria-expanded="false" aria-label="Open menu">
        <svg class="nav-icon nav-icon-open" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true">
          <path d="M4 7h16M4 12h16M4 17h16"></path>
        </svg>
        <svg class="nav-icon nav-icon-close" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true">
          <path d="M6 6l12 12M18 6L6 18"></path>
        </svg>
      </button>
    </div>
  </div>
</header>"""


def build_footer(prefix: str) -> str:
    email = PROFILE["email"]
    links = [f'<a class="text-link" href="mailto:{esc(email)}">Email</a>']
    for link in profile_urls():
        links.append(text_link(link["label"], link["url"]))
    link_html = "".join(links)
    affiliation = PROFILE["affiliation"]
    return f"""<footer class="site-footer">
  <div class="container footer-main">
    <div class="footer-brand">
      <p class="footer-name">Yiheng Cao <span class="footer-zh" lang="zh-Hans">{esc(PROFILE.get("name_zh", ""))}</span></p>
      <p class="footer-role">{esc(PROFILE["position"])} · {esc(affiliation["university"])}</p>
    </div>
    <div class="footer-links">{link_html}</div>
  </div>
  <div class="container footer-meta">
    <p>© {date.today().year} Yiheng Cao.</p>
    <p>Last updated {esc(PROFILE["site"]["last_updated"])}</p>
  </div>
</footer>"""


def build_mascot(prefix: str, active: str) -> str:
    items = []
    for key, label, path in NAV:
        current = ' aria-current="page"' if key == active else ""
        items.append(
            f'<li><a class="mascot-link" href="{esc(prefix + path)}"{current}>{esc(label)}</a></li>'
        )
    return f"""<details class="mascot" id="mascot">
  <summary class="mascot-toggle" aria-label="Open quick navigation">
    <span class="mascot-bubble" aria-hidden="true">Explore</span>
    <span class="mascot-figure">
      <img class="mascot-image" src="{esc(prefix)}assets/images/chibi-mascot.png" alt="" width="320" height="205" draggable="false">
    </span>
  </summary>
  <nav class="mascot-menu" aria-label="Quick navigation">
    <p class="mascot-menu-title">Go to</p>
    <ul class="mascot-menu-list">{"".join(items)}</ul>
  </nav>
</details>"""


def build_page_header(eyebrow: str, title: str, lede: str) -> str:
    return f"""<header class="page-header">
  <div class="container">
    <p class="eyebrow">{esc(eyebrow)}</p>
    <h1 class="page-title">{esc(title)}</h1>
    <p class="page-lede">{esc(lede)}</p>
  </div>
</header>"""


# ---------------------------------------------------------------------------
# Reusable fragments
# ---------------------------------------------------------------------------


def profile_text_links(include_email: bool = False) -> str:
    links = []
    if include_email:
        links.append(f'<a class="text-link" href="mailto:{esc(PROFILE["email"])}">Email</a>')
    for link in profile_urls():
        links.append(text_link(link["label"], link["url"]))
    return "".join(links)


def render_identity_card() -> str:
    affiliation = PROFILE["affiliation"]
    return f"""<div class="identity-card">
  <div class="identity-top">
    <div class="identity-mark" aria-hidden="true">YC</div>
    <p class="identity-kicker">At a glance</p>
  </div>
  <dl class="identity-facts">
    <div><dt>Now</dt><dd>{esc(PROFILE["position"])}<br>{esc(affiliation["university"])}</dd></div>
    <div><dt>Centre</dt><dd>{esc(affiliation["centre"])}</dd></div>
    <div><dt>Based in</dt><dd>{esc(affiliation["location"])}</dd></div>
    <div><dt>Focus</dt><dd>{esc(PROFILE.get("focus", "Generative AI for medical imaging"))}</dd></div>
  </dl>
</div>"""


def hero_actions(prefix: str) -> str:
    return (
        f'<a class="button button-primary" href="{esc(prefix)}pages/research.html">Explore research</a>'
        f'<a class="button button-secondary" href="{esc(prefix)}pages/publications.html">View publications</a>'
    )


def render_bio_paragraphs() -> str:
    return "".join(f"<p>{esc(text)}</p>" for text in PROFILE["bio"])


def render_interest_tags() -> str:
    return "".join(f'<span class="tag">{esc(item)}</span>' for item in PROFILE["research_interests"])


def research_cards() -> str:
    cards = []
    for index, direction in enumerate(PROFILE["research_directions"], start=1):
        cards.append(
            f"""<article class="direction-card">
  <p class="direction-number">{index:02d}</p>
  <h3>{esc(direction["title"])}</h3>
  <p>{esc(direction["description"])}</p>
</article>"""
        )
    return "".join(cards)


def author_list(pub: dict) -> str:
    parts = []
    self_index = pub.get("self_index")
    for index, author in enumerate(pub["authors"]):
        if index == self_index:
            parts.append(f'<strong class="author-self">{esc(author)}</strong>')
        else:
            parts.append(esc(author))
    return ", ".join(parts)


def render_pub_links(pub: dict) -> str:
    links = []
    for link in pub["links"]:
        label = link["label"]
        aria = f"{label} for {pub['title']}"
        links.append(chip_link(label, link["url"], aria))
    return "".join(links)


def render_publication(pub: dict) -> str:
    details = f' <span class="pub-details">· {esc(pub["details"])}</span>' if pub.get("details") else ""
    return f"""<article class="pub" id="{esc(pub["id"])}">
  <div class="pub-year"><time datetime="{esc(pub["year"])}">{esc(pub["year"])}</time></div>
  <div class="pub-body">
    <div class="pub-meta"><span class="tag">{esc(type_label(pub["type"]))}</span></div>
    <h3 class="pub-title">{esc(pub["title"])}</h3>
    <p class="pub-authors">{author_list(pub)}</p>
    <p class="pub-venue"><em>{esc(pub["venue"])}</em>{details}</p>
    <div class="pub-links">{render_pub_links(pub)}</div>
  </div>
</article>"""


def render_pub_compact(pub: dict) -> str:
    url = pub["links"][0]["url"]
    return f"""<article class="pub-compact">
  <div class="pub-compact-year"><time datetime="{esc(pub["year"])}">{esc(pub["year"])}</time></div>
  <div class="pub-compact-body">
    <p class="pub-compact-meta">{esc(type_label(pub["type"]))} · {esc(pub["venue_short"])}</p>
    <h3 class="pub-compact-title"><a href="{esc(url)}">{esc(pub["title"])}</a></h3>
  </div>
</article>"""


def selected_publications() -> str:
    return "".join(render_pub_compact(pub) for pub in PUBLICATIONS["first_author"][:3])


def render_education_timeline() -> str:
    items = []
    for entry in PROFILE["education"]:
        org = esc(entry["institution"])
        if entry.get("location"):
            org += f" · {esc(entry['location'])}"
        notes = []
        if entry.get("thesis"):
            english = f" <span class=\"muted\">({esc(entry['thesis_en'])})</span>" if entry.get("thesis_en") else ""
            notes.append(f'<p class="timeline-note"><span class="note-label">Thesis</span> <cite>{esc(entry["thesis"])}</cite>{english}</p>')
        if entry.get("supervisors"):
            notes.append(f'<p class="timeline-note"><span class="note-label">Supervisors</span> {esc(entry["supervisors"])}</p>')
        if entry.get("note"):
            notes.append(f'<p class="timeline-note">{esc(entry["note"])}</p>')
        items.append(
            f"""<li class="timeline-item">
  <p class="timeline-when">{period(entry["start"], entry["end"])}</p>
  <h3 class="timeline-title">{esc(entry["degree"])}</h3>
  <p class="timeline-org">{org}</p>
  {"".join(notes)}
</li>"""
        )
    return f'<ol class="timeline">{"".join(items)}</ol>'


def render_appointments_timeline() -> str:
    items = []
    for entry in PROFILE["appointments"]:
        unit = f'<br><span class="timeline-unit">{esc(entry["unit"])}</span>' if entry.get("unit") else ""
        current = '<span class="tag tag-current">Current</span>' if entry.get("end") == "Present" else ""
        items.append(
            f"""<li class="timeline-item">
  <p class="timeline-when">{period(entry["start"], entry["end"])} {current}</p>
  <h3 class="timeline-title">{esc(entry["role"])}</h3>
  <p class="timeline-org">{esc(entry["organisation"])}{unit} · {esc(entry["location"])}</p>
</li>"""
        )
    return f'<ol class="timeline">{"".join(items)}</ol>'


def render_sidebar() -> str:
    affiliation = PROFILE["affiliation"]
    return f"""<aside class="sidebar-card">
  <p class="sidebar-label">Currently</p>
  <p class="sidebar-role">{esc(PROFILE["position"])}</p>
  <p class="sidebar-org">{esc(affiliation["unit"])}<br>{esc(affiliation["university"])}</p>
  <dl class="sidebar-facts">
    <div><dt>Based in</dt><dd>{esc(affiliation["location"])}</dd></div>
    <div><dt>Email</dt><dd><a class="text-link" href="mailto:{esc(PROFILE["email"])}">{esc(PROFILE["email"])}</a></dd></div>
  </dl>
  <div class="sidebar-links">{profile_text_links()}</div>
</aside>"""


def first_author_list() -> str:
    return "".join(render_publication(pub) for pub in PUBLICATIONS["first_author"])


def coauthor_disclosure() -> str:
    count = len(PUBLICATIONS["co_author"])
    items = "".join(render_publication(pub) for pub in PUBLICATIONS["co_author"])
    return f"""<details class="coauthor-disclosure" id="co-authored">
  <summary>
    <span class="summary-label">Co-authored publications <span class="summary-count">{count}</span></span>
  </summary>
  <div class="coauthor-body">
    <p class="disclosure-note">Newest first.</p>
    <div class="pub-list">{items}</div>
  </div>
</details>"""


def render_project() -> str:
    cards = []
    for project in PROJECTS["projects"]:
        cards.append(
            f"""<article class="project-card">
  <div class="project-top">
    <span class="tag tag-accent">NSFC · RFIS-I</span>
    <span class="project-status">{esc(project["status"])}</span>
  </div>
  <h3 class="project-title">{esc(project["title"])}</h3>
  <dl class="project-meta">
    <div><dt>Role</dt><dd>{esc(project["role"])}</dd></div>
    <div><dt>Funder</dt><dd>{esc(project["funder"])}</dd></div>
    <div><dt>Scheme</dt><dd>{esc(project["scheme"])}</dd></div>
    <div><dt>Period</dt><dd>{esc(project["start"])}–{esc(project["end"])}</dd></div>
  </dl>
</article>"""
        )
    return "".join(cards)


def render_code_block() -> str:
    rows = []
    for pub in PUBLICATIONS["first_author"]:
        for link in pub["links"]:
            if link["label"].lower() != "code":
                continue
            repo = link["url"].rstrip("/").rsplit("/", 1)[-1]
            rows.append(
                f"""<li class="code-item">
  <span class="code-venue">{esc(pub["venue_short"])} {esc(pub["year"])}</span>
  {text_link(repo, link["url"], f"Code for {pub['title']}")}
</li>"""
            )
    if not rows:
        return ""
    return f"""<div class="detail-panel">
  <p class="section-label">Open source</p>
  <h2 class="detail-title">Code</h2>
  <p class="detail-note">Code accompanying selected first-author papers.</p>
  <ul class="code-list">{"".join(rows)}</ul>
</div>"""


def render_teaching_entries() -> str:
    cards = []
    for entry in TEACHING["entries"]:
        courses = "".join(f"<li>{esc(course)}</li>" for course in entry["courses"])
        meta = esc(entry["level"])
        if entry.get("hours"):
            meta += f" · {esc(entry['hours'])}"
        cards.append(
            f"""<article class="teaching-card">
  <p class="teaching-period">{esc(entry["period"])}</p>
  <div class="teaching-body">
    <p class="teaching-role">{esc(entry["role"])}</p>
    <h3>{esc(entry["institution"])}</h3>
    <ul class="course-list">{courses}</ul>
    <p class="teaching-meta">{meta}</p>
  </div>
</article>"""
        )
    return "".join(cards)


def render_contact_card() -> str:
    affiliation = PROFILE["affiliation"]
    return f"""<aside class="identity-card">
  <div class="identity-top">
    <div class="identity-mark" aria-hidden="true">YC</div>
    <p class="identity-kicker">Affiliation</p>
  </div>
  <dl class="identity-facts">
    <div><dt>Position</dt><dd>{esc(PROFILE["position"])}</dd></div>
    <div><dt>Unit</dt><dd>{esc(affiliation["unit"])}<br>{esc(affiliation["university"])}</dd></div>
    <div><dt>Centre</dt><dd>{esc(affiliation["centre"])}</dd></div>
    <div><dt>Location</dt><dd>{esc(affiliation["location"])}</dd></div>
  </dl>
</aside>"""


def render_profile_cards() -> str:
    cards = []
    for link in profile_urls():
        cards.append(
            f"""<a class="profile-card" href="{esc(link["url"])}">
  <span class="profile-card-label">{esc(link["label"])}</span>
  <span class="profile-card-handle">{esc(link["handle"])}</span>
  <span class="link-arrow" aria-hidden="true">↗</span>
</a>"""
        )
    return "".join(cards)


def cv_education_entries() -> str:
    rows = []
    for entry in PROFILE["education"]:
        thesis = ""
        if entry.get("thesis"):
            english = f" ({esc(entry['thesis_en'])})" if entry.get("thesis_en") else ""
            thesis = f'<p class="cv-entry-note"><em>{esc(entry["thesis"])}</em>{english}</p>'
        rows.append(
            f"""<li>
  <p class="cv-entry-when">{period(entry["start"], entry["end"])}</p>
  <p class="cv-entry-title">{esc(entry["degree"])}</p>
  <p class="cv-entry-org">{esc(entry["institution"])} · {esc(entry["location"])}</p>
  {thesis}
</li>"""
        )
    return "".join(rows)


def cv_appointment_entries() -> str:
    rows = []
    for entry in PROFILE["appointments"]:
        unit = f"<br>{esc(entry['unit'])}" if entry.get("unit") else ""
        rows.append(
            f"""<li>
  <p class="cv-entry-when">{period(entry["start"], entry["end"])}</p>
  <p class="cv-entry-title">{esc(entry["role"])}</p>
  <p class="cv-entry-org">{esc(entry["organisation"])}{unit} · {esc(entry["location"])}</p>
</li>"""
        )
    return "".join(rows)


def cv_teaching_entries() -> str:
    rows = []
    for entry in TEACHING["entries"]:
        courses = "; ".join(entry["courses"])
        rows.append(
            f"""<li>
  <p class="cv-entry-when">{esc(entry["period"])}</p>
  <p class="cv-entry-title">{esc(entry["role"])} · {esc(entry["institution"])}</p>
  <p class="cv-entry-org">{esc(courses)} · {esc(entry["level"])}{(" · " + esc(entry["hours"])) if entry.get("hours") else ""}</p>
</li>"""
        )
    return "".join(rows)


def render_cv_sheet(prefix: str) -> str:
    affiliation = PROFILE["affiliation"]
    education = cv_education_entries()
    appointments = cv_appointment_entries()
    teaching = cv_teaching_entries()
    project = PROJECTS["projects"][0]
    first_count = len(PUBLICATIONS["first_author"])
    co_count = len(PUBLICATIONS["co_author"])
    return f"""<div class="cv-head">
  <div>
    <h2 class="cv-name">Yiheng Cao</h2>
    <p class="cv-role">{esc(PROFILE["position"])}</p>
    <p class="cv-org">{esc(affiliation["unit"])}<br>{esc(affiliation["university"])}</p>
  </div>
  <dl class="cv-contact">
    <div><dt>Email</dt><dd><a class="text-link" href="mailto:{esc(PROFILE["email"])}">{esc(PROFILE["email"])}</a></dd></div>
    <div><dt>Location</dt><dd>{esc(affiliation["location"])}</dd></div>
    <div><dt>Website</dt><dd><a class="text-link" href="{esc(site_url())}">cyiheng.github.io</a></dd></div>
  </dl>
</div>

<div class="cv-section">
  <h2 class="cv-section-title">Education</h2>
  <ol class="cv-entries">{education}</ol>
</div>

<div class="cv-section">
  <h2 class="cv-section-title">Appointments</h2>
  <ol class="cv-entries">{appointments}</ol>
</div>

<div class="cv-section">
  <h2 class="cv-section-title">Research funding</h2>
  <p class="cv-funding"><strong>{esc(project["role"])}</strong>, {esc(project["scheme"])}, {esc(project["funder"])}, {esc(project["start"])}–{esc(project["end"])}. <em>{esc(project["title"])}</em>.</p>
</div>

<div class="cv-section">
  <h2 class="cv-section-title">Teaching</h2>
  <ol class="cv-entries">{teaching}</ol>
</div>

<div class="cv-section">
  <h2 class="cv-section-title">Publications</h2>
  <p class="cv-pubs">{first_count} first-author and {co_count} co-authored peer-reviewed publications. <a class="text-link" href="{esc(prefix)}pages/publications.html">View the full list<span class="link-arrow" aria-hidden="true">↗</span></a></p>
</div>

<p class="cv-updated">Last updated: {esc(PROFILE["site"]["last_updated"])}.</p>"""


def json_ld() -> str:
    affiliation = PROFILE["affiliation"]
    data = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": PROFILE["name"],
        "url": site_url(),
        "jobTitle": PROFILE["position"],
        "worksFor": {
            "@type": "CollegeOrUniversity",
            "name": affiliation["university"],
        },
        "affiliation": {
            "@type": "Organization",
            "name": affiliation["university"],
            "department": affiliation["unit"],
        },
        "email": PROFILE["email"],
        "sameAs": [link["url"] for link in profile_urls()],
        "knowsAbout": PROFILE["research_interests"],
    }
    payload = json.dumps(data, ensure_ascii=False, indent=2).replace("</", "<\\/")
    return f'<script type="application/ld+json">\n{payload}\n</script>'


# ---------------------------------------------------------------------------
# Page assembly
# ---------------------------------------------------------------------------


def make_context(prefix: str, active: str, page_key: str) -> dict[str, str]:
    return {
        "prefix": prefix,
        "active": active,
        "header": build_header(prefix, active),
        "footer": build_footer(prefix),
        "mascot": build_mascot(prefix, active),
        "name": esc(PROFILE["name"]),
        "email": esc(PROFILE["email"]),
        "position": esc(PROFILE["position"]),
        "bio_short": esc(PROFILE["bio_short"]),
        "hero_actions": hero_actions(prefix),
        "hero_links": profile_text_links(include_email=True),
        "identity_card": render_identity_card(),
        "research_cards": research_cards(),
        "selected_pubs": selected_publications(),
        "bio_paragraphs": render_bio_paragraphs(),
        "sidebar_card": render_sidebar(),
        "interest_tags": render_interest_tags(),
        "education_timeline": render_education_timeline(),
        "appointments_timeline": render_appointments_timeline(),
        "research_statement": esc(PROFILE["research_statement"]),
        "project": render_project(),
        "code_block": render_code_block(),
        "first_author_list": first_author_list(),
        "coauthor_disclosure": coauthor_disclosure(),
        "first_author_count": str(len(PUBLICATIONS["first_author"])),
        "areas": "".join(f'<span class="tag">{esc(item)}</span>' for item in TEACHING["areas"]),
        "teaching_entries": render_teaching_entries(),
        "cv_sheet": render_cv_sheet(prefix),
        "contact_card": render_contact_card(),
        "profile_cards": render_profile_cards(),
    }


def page_specs() -> dict[str, dict]:
    return {
        "home": {
            "template": "home.html",
            "output": "index.html",
            "title": "Yiheng Cao — Assistant Professor",
            "description": PROFILE["site"]["description"],
            "prefix": "",
            "active": "home",
            "header": None,
            "json_ld": True,
        },
        "about": {
            "template": "about.html",
            "output": "pages/about.html",
            "title": "About — Yiheng Cao",
            "description": "About Yiheng Cao: education, academic appointments, and research interests.",
            "prefix": "../",
            "active": "about",
            "header": ("About", "About", "I work at the intersection of generative AI, medical imaging, and clinical translation."),
        },
        "research": {
            "template": "research.html",
            "output": "pages/research.html",
            "title": "Research — Yiheng Cao",
            "description": "Research directions, funded project, and open-source code by Yiheng Cao on generative AI, foundation models, 3D vision, and medical imaging.",
            "prefix": "../",
            "active": "research",
            "header": ("Research", "Research", "Generative AI, foundation models, and machine learning for medical imaging — from controllable synthesis to clinically grounded evaluation."),
        },
        "publications": {
            "template": "publications.html",
            "output": "pages/publications.html",
            "title": "Publications — Yiheng Cao",
            "description": "Peer-reviewed publications by Yiheng Cao, including first-author and co-authored journal articles and conference papers.",
            "prefix": "../",
            "active": "publications",
            "header": ("Publications", "Publications", "Peer-reviewed journal articles and conference papers. First-author work is listed first; co-authored publications are available below."),
        },
        "teaching": {
            "template": "teaching.html",
            "output": "pages/teaching.html",
            "title": "Teaching — Yiheng Cao",
            "description": "Teaching experience of Yiheng Cao in programming, operational research, and graduate research co-mentoring.",
            "prefix": "../",
            "active": "teaching",
            "header": ("Teaching", "Teaching", "Teaching experience across programming, operational research, and graduate research co-mentoring."),
        },
        "cv": {
            "template": "cv.html",
            "output": "pages/cv.html",
            "title": "CV — Yiheng Cao",
            "description": "Academic CV of Yiheng Cao: education, appointments, research funding, teaching, and publications.",
            "prefix": "../",
            "active": "cv",
            "header": ("Curriculum vitae", "Curriculum vitae", "A concise overview of my academic background, appointments, funding, teaching, and publications."),
        },
        "contact": {
            "template": "contact.html",
            "output": "pages/contact.html",
            "title": "Contact — Yiheng Cao",
            "description": "Contact Yiheng Cao, Assistant Professor at Xi'an Jiaotong-Liverpool University.",
            "prefix": "../",
            "active": "contact",
            "header": ("Contact", "Get in touch", "Email is the best way to reach me for research inquiries, collaborations, or speaking invitations."),
        },
    }


def build_page(key: str, spec: dict, json_ld_value: str = "") -> str:
    ctx = make_context(spec["prefix"], spec["active"], key)
    if spec["header"]:
        ctx["page_header"] = build_page_header(*spec["header"])
    ctx.update(
        {
            "page_title": spec["title"],
            "og_title": spec["title"],
            "page_description": spec["description"],
            "canonical": canonical(spec["output"]),
            "site_name": PROFILE["site"]["name"],
            "og_image": canonical("assets/images/og-card.png"),
            "json_ld": json_ld_value,
        }
    )
    ctx["content"] = render_template(spec["template"], ctx)
    return render_template("base.html", ctx)


def build_404() -> str:
    prefix = site_url()
    ctx = make_context(prefix, "", "404")
    ctx.update(
        {
            "page_title": "Page not found — Yiheng Cao",
            "og_title": "Page not found — Yiheng Cao",
            "page_description": "The requested page could not be found. Return to Yiheng Cao's academic website to browse research, publications, and contact information.",
            "canonical": canonical("404.html"),
            "site_name": PROFILE["site"]["name"],
            "og_image": canonical("assets/images/og-card.png"),
            "json_ld": "",
        }
    )
    ctx["content"] = render_template("404.html", ctx)
    return render_template("base.html", ctx)


def build_sitemap() -> str:
    paths = [
        ("", "1.0"),
        ("pages/about.html", "0.8"),
        ("pages/research.html", "0.8"),
        ("pages/publications.html", "0.9"),
        ("pages/teaching.html", "0.6"),
        ("pages/cv.html", "0.7"),
        ("pages/contact.html", "0.6"),
    ]
    today = date.today().isoformat()
    rows = []
    for path, priority in paths:
        loc = site_url() + path
        rows.append(
            f"  <url>\n    <loc>{esc(loc)}</loc>\n    <lastmod>{today}</lastmod>\n    <priority>{priority}</priority>\n  </url>"
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(rows)
        + "\n</urlset>\n"
    )


def build_robots() -> str:
    return f"User-agent: *\nAllow: /\nSitemap: {site_url()}sitemap.xml\n"


def validate_data() -> None:
    if PUBLICATIONS["counts"]["first_author"] != len(PUBLICATIONS["first_author"]):
        raise ValueError("First-author publication count does not match the list.")
    if PUBLICATIONS["counts"]["co_author"] != len(PUBLICATIONS["co_author"]):
        raise ValueError("Co-author publication count does not match the list.")
    ids = [pub["id"] for group in ("first_author", "co_author") for pub in PUBLICATIONS[group]]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate publication ids found.")
    for group in ("first_author", "co_author"):
        for pub in PUBLICATIONS[group]:
            if not pub.get("links"):
                raise ValueError(f"No link for publication {pub['id']}.")
    if not PROJECTS.get("projects"):
        raise ValueError("No research projects found.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=str(ROOT), help="output directory (default: project root)")
    args = parser.parse_args()

    global PROFILE, PUBLICATIONS, PROJECTS, TEACHING
    PROFILE = load_json("profile.json")
    PUBLICATIONS = load_json("publications.json")
    PROJECTS = load_json("projects.json")
    TEACHING = load_json("teaching.json")
    validate_data()

    output = Path(args.output).resolve()
    output.mkdir(parents=True, exist_ok=True)

    og_image = ROOT / "assets" / "images" / "og-card.png"
    if not og_image.is_file():
        raise FileNotFoundError(
            "assets/images/og-card.png is missing. Run scripts/make_og_card.py or restore the image."
        )

    if output != ROOT:
        shutil.copytree(ROOT / "assets", output / "assets", dirs_exist_ok=True)
        downloads = ROOT / "downloads"
        if downloads.is_dir():
            shutil.copytree(downloads, output / "downloads", dirs_exist_ok=True)
        nojekyll = ROOT / ".nojekyll"
        if nojekyll.is_file():
            shutil.copy2(nojekyll, output / ".nojekyll")
        cname = ROOT / "CNAME"
        if cname.is_file():
            shutil.copy2(cname, output / "CNAME")

    # GitHub Pages only needs the marker file to exist; keep it empty so it
    # also satisfies the validator's strict "zero-byte .nojekyll" check.
    (output / ".nojekyll").write_bytes(b"")

    specs = page_specs()
    for key, spec in specs.items():
        target = output / spec["output"]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(build_page(key, spec, json_ld() if spec.get("json_ld") else ""), encoding="utf-8")
        print(f"wrote {spec['output']}")

    (output / "404.html").write_text(build_404(), encoding="utf-8")
    (output / "sitemap.xml").write_text(build_sitemap(), encoding="utf-8")
    (output / "robots.txt").write_text(build_robots(), encoding="utf-8")
    print("wrote 404.html, sitemap.xml, robots.txt")
    print(f"Built {len(specs) + 1} pages into {output}")


if __name__ == "__main__":
    main()
