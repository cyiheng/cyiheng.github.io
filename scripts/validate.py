#!/usr/bin/env python3
"""Validate the built site, its content model, and the required project docs.

Standard library only. Run from anywhere:

    python scripts/validate.py

The check deliberately combines four things:
- content/data integrity (counts, ordering, publication links);
- generated-HTML structure, internal links, assets, metadata and basic accessibility;
- deployment prerequisites (.nojekyll, sitemap, robots, workflow);
- privacy guardrails (no unexpected email addresses, phone numbers, or source PDFs).

Exit status is 0 only when every error-level check passes.
"""

from __future__ import annotations

import argparse
import json
import re
import struct
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]

PAGE_FILES = [
    "index.html",
    "pages/about.html",
    "pages/research.html",
    "pages/publications.html",
    "pages/teaching.html",
    "pages/cv.html",
    "pages/contact.html",
    "404.html",
]

REQUIRED_FILES = [
    "README.md",
    "AGENTS.md",
    "index.html",
    "404.html",
    "robots.txt",
    "sitemap.xml",
    ".nojekyll",
    ".gitignore",
    "assets/css/style.css",
    "assets/js/site.js",
    "assets/icons/favicon.svg",
    "assets/images/og-card.png",
    "data/profile.json",
    "data/publications.json",
    "data/projects.json",
    "data/teaching.json",
    "downloads/README.md",
    "scripts/build.py",
    "scripts/make_og_card.py",
    "scripts/validate.py",
    "docs/content-audit.md",
    "docs/design-decisions.md",
    "docs/deployment-guide.md",
    "docs/maintenance-guide.md",
    "docs/privacy-checklist.md",
    ".github/workflows/pages.yml",
    ".icm/CONTEXT.md",
    ".icm/01_content/CONTEXT.md",
    ".icm/01_content/check.md",
    ".icm/02_build/CONTEXT.md",
    ".icm/02_build/check.md",
    ".icm/03_qa/CONTEXT.md",
    ".icm/03_qa/check.md",
    ".icm/04_deploy/CONTEXT.md",
    ".icm/04_deploy/check.md",
]

VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}
HIDDEN_TAGS = {"script", "style", "template", "svg"}
HEADING_RE = re.compile(r"h([1-6])$")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
MOBILE_RE = re.compile(r"(?<!\d)(?:\+?86[\s-]?)?1[3-9]\d{9}(?!\d)")
PHONE_LABEL_RE = re.compile(
    r"\b(?:phone|telephone|mobile|tel\.?|date of birth|d\.o\.b\.|passport|nationality|citizenship|home address)\b",
    re.IGNORECASE,
)
LOCAL_PATH_RE = re.compile(r"(?i)(?:[A-Z]:\\|/(?:Users|home)/|file:///)")


class Findings:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.infos: list[str] = []

    def error(self, relation: str, message: str) -> None:
        self.errors.append(f"{relation}: {message}")

    def warn(self, relation: str, message: str) -> None:
        self.warnings.append(f"{relation}: {message}")

    def info(self, message: str) -> None:
        self.infos.append(message)


class Page(HTMLParser):
    """Collect enough structure from one generated page for static QA."""

    def __init__(self, relation: str) -> None:
        super().__init__(convert_charrefs=True)
        self.relation = relation
        self.ids: list[str] = []
        self.duplicate_ids: list[str] = []
        self.links: list[dict] = []
        self.resources: list[dict] = []
        self.headings: list[tuple[int, int]] = []
        self.buttons: list[dict] = []
        self.images: list[dict] = []
        self.meta: dict[str, str] = {}
        self.og: dict[str, str] = {}
        self.twitter: dict[str, str] = {}
        self.canonical: str | None = None
        self.description: str | None = None
        self.viewport: str | None = None
        self.lang: str | None = None
        self.title_parts: list[str] = []
        self.in_title = False
        self.main_count = 0
        self.main_id: str | None = None
        self.skip_link: str | None = None
        self.aria_current: list[dict] = []
        self.aria_refs: list[tuple[str, str, int]] = []
        self.inline_handlers: list[tuple[str, str, int]] = []
        self.json_ld_parts: list[str] = []
        self.in_jsonld = False
        self.json_ld_count = 0
        self.nav_count = 0
        self.nav_unlabelled = 0
        self.hidden_stack: list[bool] = []
        self.anchor_stack: list[dict | None] = []
        self.button_stack: list[dict] = []
        self.noscript_count = 0
        self.style_count = 0
        self.iframe_count = 0
        self.target_blank: list[dict] = []
        self.svg_without_label = 0

    # -- parsing ---------------------------------------------------------
    def _hidden(self) -> bool:
        return bool(self.hidden_stack and self.hidden_stack[-1])

    def handle_starttag(self, tag: str, attrs_list: list[tuple[str, str | None]]) -> None:
        attrs = {name.lower(): (value if value is not None else "") for name, value in attrs_list}
        line = self.getpos()[0]
        self._open_tag(tag, attrs, line)

    def handle_startendtag(self, tag: str, attrs_list: list[tuple[str, str | None]]) -> None:
        attrs = {name.lower(): (value if value is not None else "") for name, value in attrs_list}
        line = self.getpos()[0]
        self._open_tag(tag, attrs, line)
        if tag not in VOID_TAGS:
            self._close_tag(tag)

    def handle_endtag(self, tag: str) -> None:
        self._close_tag(tag)

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_parts.append(data)
        if self.in_jsonld:
            self.json_ld_parts.append(data)
        if not self._hidden():
            for anchor in self.anchor_stack:
                if anchor is not None:
                    anchor["text"].append(data)
            if self.button_stack:
                self.button_stack[-1]["text"].append(data)

    # -- internals -------------------------------------------------------
    def _open_tag(self, tag: str, attrs: dict[str, str], line: int) -> None:
        tag = tag.lower()
        if tag not in VOID_TAGS:
            hidden = attrs.get("aria-hidden", "").lower() == "true" or tag in HIDDEN_TAGS
            self.hidden_stack.append(hidden or self._hidden())

        if "id" in attrs and attrs["id"]:
            if attrs["id"] in self.ids:
                self.duplicate_ids.append(attrs["id"])
            self.ids.append(attrs["id"])

        for name in attrs:
            if name.startswith("on"):
                self.inline_handlers.append((tag, name, line))
        for name in ("aria-controls", "aria-labelledby", "aria-describedby"):
            if attrs.get(name):
                for ref in attrs[name].split():
                    self.aria_refs.append((name, ref, line))

        if tag == "html":
            self.lang = attrs.get("lang", "")
        elif tag == "title":
            self.in_title = True
        elif tag == "meta":
            name = attrs.get("name", "").lower()
            prop = attrs.get("property", "").lower()
            content = attrs.get("content", "")
            if name and content:
                self.meta[name] = content
            if prop and content:
                self.og[prop] = content
            if name.startswith("twitter:") and content:
                self.twitter[name] = content
            if name == "description":
                self.description = content
            if name == "viewport":
                self.viewport = content
        elif tag == "link":
            rel = attrs.get("rel", "").lower()
            href = attrs.get("href", "")
            if "canonical" in rel:
                self.canonical = href
            if href and ("stylesheet" in rel or "icon" in rel):
                self.resources.append({"tag": tag, "attr": "href", "url": href, "line": line})
        elif tag == "a":
            href = attrs.get("href")
            if href:
                anchor = {
                    "href": href,
                    "text": [],
                    "aria": attrs.get("aria-label", ""),
                    "title": attrs.get("title", ""),
                    "line": line,
                }
                self.links.append(anchor)
                self.anchor_stack.append(anchor)
                if attrs.get("aria-current") == "page":
                    self.aria_current.append(anchor)
                if attrs.get("target", "").lower() == "_blank":
                    self.target_blank.append(anchor)
            else:
                self.anchor_stack.append(None)
            if "skip-link" in attrs.get("class", "").split() and href:
                self.skip_link = href
        elif tag == "button":
            button = {
                "text": [],
                "aria": attrs.get("aria-label", ""),
                "title": attrs.get("title", ""),
                "line": line,
            }
            self.buttons.append(button)
            self.button_stack.append(button)
        elif tag == "img":
            self.images.append({
                "alt": attrs.get("alt"),
                "src": attrs.get("src", ""),
                "line": line,
            })
            if attrs.get("src"):
                self.resources.append({"tag": tag, "attr": "src", "url": attrs["src"], "line": line})
        elif tag == "script":
            if attrs.get("src"):
                self.resources.append({"tag": tag, "attr": "src", "url": attrs["src"], "line": line})
            if attrs.get("type", "").lower() == "application/ld+json":
                self.in_jsonld = True
                self.json_ld_count += 1
                self.json_ld_parts = []
        elif tag == "nav":
            self.nav_count += 1
            if not (attrs.get("aria-label") or attrs.get("aria-labelledby")):
                self.nav_unlabelled += 1
        elif tag == "main":
            self.main_count += 1
            self.main_id = attrs.get("id")
        elif tag == "iframe":
            self.iframe_count += 1
        elif tag == "noscript":
            self.noscript_count += 1
        elif tag == "style":
            self.style_count += 1
        elif tag == "svg" and not (attrs.get("aria-hidden") == "true" or attrs.get("aria-label") or attrs.get("title")):
            self.svg_without_label += 1

        match = HEADING_RE.match(tag)
        if match:
            self.headings.append((int(match.group(1)), line))

    def _close_tag(self, tag: str) -> None:
        tag = tag.lower()
        if tag == "title":
            self.in_title = False
        if tag == "a" and self.anchor_stack:
            self.anchor_stack.pop()
        if tag == "button" and self.button_stack:
            self.button_stack.pop()
        if tag == "script" and self.in_jsonld:
            self.in_jsonld = False
        if tag not in VOID_TAGS and self.hidden_stack:
            self.hidden_stack.pop()

    @property
    def title(self) -> str:
        return " ".join("".join(self.title_parts).split())


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def site_url(profile: dict) -> str:
    return str(profile["site"]["url"]).rstrip("/") + "/"


def relative_posix(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def is_html(relation: str) -> bool:
    return relation.endswith((".html", ".htm"))


def canonical_for(relation: str, base: str) -> str:
    if relation == "index.html":
        return base
    return base + relation


def check_required_files(findings: Findings) -> None:
    for relative in REQUIRED_FILES:
        if not (ROOT / relative).is_file():
            findings.error(relative, "required file is missing")
    for directory in ("pages", "assets/css", "assets/js", "assets/images", "assets/icons", "data", "downloads", "docs", "scripts", "templates", ".github/workflows", ".icm"):
        if not (ROOT / directory).is_dir():
            findings.error(directory, "required directory is missing")


def check_data(findings: Findings) -> tuple[dict, dict, dict, dict]:
    profile = load_json(ROOT / "data/profile.json")
    publications = load_json(ROOT / "data/publications.json")
    projects = load_json(ROOT / "data/projects.json")
    teaching = load_json(ROOT / "data/teaching.json")

    # Profile basics -----------------------------------------------------
    if not profile.get("name") or not profile.get("position"):
        findings.error("data/profile.json", "name and position are required")
    if not profile.get("email") or "@" not in profile["email"]:
        findings.error("data/profile.json", "a public email is required")
    if not profile.get("site", {}).get("url", "").startswith("https://"):
        findings.error("data/profile.json", "site.url must be https")
    if not profile.get("site", {}).get("url", "").endswith("/"):
        findings.error("data/profile.json", "site.url should end in a slash")
    for key in ("bio", "bio_short", "focus", "research_statement", "research_interests", "research_directions", "education", "appointments", "links"):
        if not profile.get(key):
            findings.error("data/profile.json", f"missing or empty {key!r}")
    for link in profile.get("links", []):
        if not str(link.get("url", "")).startswith("https://"):
            findings.error("data/profile.json", f"profile link is not https: {link.get('url')!r}")
    for education in profile.get("education", []):
        if not education.get("degree") or not education.get("institution"):
            findings.error("data/profile.json", "education entry needs degree and institution")
    for appointment in profile.get("appointments", []):
        if not appointment.get("role") or not appointment.get("organisation"):
            findings.error("data/profile.json", "appointment entry needs role and organisation")

    # Publications -------------------------------------------------------
    counts = publications.get("counts", {})
    groups = ("first_author", "co_author")
    for group in groups:
        items = publications.get(group, [])
        if counts.get(group) != len(items):
            findings.error("data/publications.json", f"counts.{group}={counts.get(group)} but list has {len(items)}")
        years = [item.get("year") for item in items]
        if years != sorted(years, reverse=True):
            findings.error("data/publications.json", f"{group} is not sorted newest first")
        for item in items:
            pid = item.get("id", "<missing id>")
            for field in ("title", "authors", "venue", "type", "year", "links"):
                if not item.get(field):
                    findings.error("data/publications.json", f"{pid}: missing {field!r}")
            if item.get("type") not in {"journal", "conference", "workshop"}:
                findings.error("data/publications.json", f"{pid}: unexpected type {item.get('type')!r}")
            officers = item.get("authors", [])
            self_index = item.get("self_index")
            if not isinstance(self_index, int) or self_index < 0 or self_index >= len(officers):
                findings.error("data/publications.json", f"{pid}: invalid self_index")
            elif "Cao" not in officers[self_index]:
                findings.error("data/publications.json", f"{pid}: self_index does not point at Cao")
            if not any("Cao" in author for author in officers):
                findings.error("data/publications.json", f"{pid}: Yiheng Cao is not in authors")
            for link in item.get("links", []):
                if not str(link.get("url", "")).startswith("https://"):
                    findings.error("data/publications.json", f"{pid}: non-https link {link.get('url')!r}")
    ids = [item.get("id") for group in groups for item in publications.get(group, [])]
    duplicates = sorted({pid for pid in ids if ids.count(pid) > 1})
    if duplicates:
        findings.error("data/publications.json", f"duplicate ids: {duplicates}")

    # Projects and teaching ---------------------------------------------
    projects_list = projects.get("projects", [])
    if len(projects_list) < 1:
        findings.error("data/projects.json", "at least one project is required")
    for project in projects_list:
        for field in ("title", "role", "funder", "scheme", "start", "end", "status"):
            if not project.get(field):
                findings.error("data/projects.json", f"project missing {field!r}")
    teaching_entries = teaching.get("entries", [])
    if not teaching_entries:
        findings.error("data/teaching.json", "at least one teaching entry is required")
    for entry in teaching_entries:
        for field in ("role", "institution", "courses", "level", "period"):
            if not entry.get(field):
                findings.error("data/teaching.json", f"teaching entry missing {field!r}")

    findings.info(f"profile: {profile.get('name')} — {profile.get('position')}")
    findings.info(
        "publications: "
        f"{len(publications.get('first_author', []))} first-author, "
        f"{len(publications.get('co_author', []))} co-authored"
    )
    return profile, publications, projects, teaching


def parse_pages(findings: Findings) -> dict[str, Page]:
    pages: dict[str, Page] = {}
    for relative in PAGE_FILES:
        path = ROOT / relative
        if not path.is_file():
            findings.error(relative, "page is missing")
            continue
        parser = Page(relative)
        try:
            parser.feed(path.read_text(encoding="utf-8"))
            parser.close()
        except Exception as exc:  # noqa: BLE001 - report malformed HTML as a finding
            findings.error(relative, f"could not parse HTML: {exc}")
            continue
        pages[relative] = parser
    return pages


def link_target(doc: str, url: str, base: str) -> tuple[str | None, str, bool]:
    """Return (target relation, fragment, is_external).

    Absolute URLs on the site's own base are treated as internal, so the 404
    page's absolute navigation is checked too.
    """
    if url.startswith(base):
        rest = url[len(base):]
        parts = urlsplit(rest)
        target = unquote(parts.path) or "index.html"
        return target.lstrip("/"), parts.fragment, False
    parts = urlsplit(url)
    if parts.scheme:
        return None, parts.fragment, True
    if url.startswith("//"):
        return None, parts.fragment, True
    if not parts.path:
        return doc, parts.fragment, False
    base_dir = Path(doc).parent
    target = (base_dir / unquote(parts.path)).resolve()
    try:
        relation = target.relative_to(ROOT).as_posix()
    except ValueError:
        return None, parts.fragment, False
    return relation, parts.fragment, False


def check_page_metadata(findings: Findings, pages: dict[str, Page], base: str) -> None:
    for relation, page in sorted(pages.items()):
        expected_canonical = canonical_for(relation, base)
        if page.lang != "en":
            findings.error(relation, f"html lang is {page.lang!r}, expected 'en'")
        if not page.title:
            findings.error(relation, "missing <title>")
        elif len(page.title) > 70:
            findings.warn(relation, f"title is {len(page.title)} characters (recommended <= 70)")
        if not page.description:
            findings.error(relation, "missing meta description")
        elif not 50 <= len(page.description) <= 170:
            findings.warn(relation, f"description is {len(page.description)} characters (recommended 50-170)")
        if not page.viewport or "width=device-width" not in page.viewport:
            findings.error(relation, "viewport meta should include width=device-width")
        if page.canonical != expected_canonical:
            findings.error(relation, f"canonical is {page.canonical!r}, expected {expected_canonical!r}")
        if page.og.get("og:url") != expected_canonical:
            findings.error(relation, f"og:url is {page.og.get('og:url')!r}, expected {expected_canonical!r}")
        for key in ("og:title", "og:description", "og:image", "og:type", "og:site_name"):
            if not page.og.get(key):
                findings.error(relation, f"missing {key}")
        for key in ("twitter:card", "twitter:title", "twitter:description", "twitter:image"):
            if not page.twitter.get(key):
                findings.error(relation, f"missing {key}")
        if page.og.get("og:image") and not str(page.og["og:image"]).startswith("https://"):
            findings.error(relation, "og:image must be https")
        if not page.og.get("og:image", "").endswith("/assets/images/og-card.png"):
            findings.error(relation, "og:image does not point at assets/images/og-card.png")
        if page.skip_link != "#main":
            findings.error(relation, "missing skip link to #main")
        if page.main_count != 1:
            findings.error(relation, f"expected exactly one <main>, found {page.main_count}")
        if page.main_id != "main":
            findings.error(relation, "main element should have id='main'")
        if page.nav_unlabelled:
            findings.error(relation, f"{page.nav_unlabelled} nav landmark(s) without an accessible name")
        if page.title and page.og.get("og:title") and page.title != page.og["og:title"]:
            findings.warn(relation, "title and og:title differ")
        if page.description and page.og.get("og:description") and page.description != page.og["og:description"]:
            findings.warn(relation, "description and og:description differ")
        if page.duplicate_ids:
            findings.error(relation, f"duplicate ids: {sorted(set(page.duplicate_ids))}")
        if page.inline_handlers:
            findings.error(relation, f"inline event handler(s) found at lines {[line for _, _, line in page.inline_handlers]}")
        if page.style_count:
            findings.warn(relation, f"{page.style_count} inline <style> block(s) found")
        if page.iframe_count:
            findings.warn(relation, f"{page.iframe_count} iframe(s) found; check title attributes")
        if page.svg_without_label:
            findings.warn(relation, f"{page.svg_without_label} SVG(s) without aria-hidden or a label")
        if page.json_ld_count > 1:
            findings.error(relation, "more than one JSON-LD block")
        if page.json_ld_parts:
            try:
                data = json.loads("".join(page.json_ld_parts))
                if data.get("@context") != "https://schema.org" or data.get("@type") != "Person":
                    findings.error(relation, "JSON-LD should describe a schema.org Person")
            except json.JSONDecodeError as exc:
                findings.error(relation, f"JSON-LD does not parse: {exc}")
        if relation == "index.html" and not page.json_ld_parts:
            findings.error(relation, "home page is missing Person JSON-LD")
        if [level for level, _ in page.headings].count(1) != 1:
            findings.error(relation, "expected exactly one h1")
        previous = 0
        for level, line in page.headings:
            if previous and level > previous + 1:
                findings.error(relation, f"heading level jump from h{previous} to h{level} at line {line}")
            previous = level
        if relation != "404.html":
            if not page.aria_current:
                findings.error(relation, "expected at least one aria-current='page' nav link")
            else:
                for current in page.aria_current:
                    if current["href"]:
                        target, _, external = link_target(relation, current["href"], base)
                        if external or target != relation:
                            findings.error(relation, "aria-current link does not point at this page")

        # Accessible names on links and buttons.
        for anchor in page.links:
            text = " ".join("".join(anchor["text"]).split())
            if not (text or anchor["aria"] or anchor["title"]):
                findings.error(relation, f"link at line {anchor['line']} has no accessible name: {anchor['href']!r}")
        for button in page.buttons:
            text = " ".join("".join(button["text"]).split())
            if not (text or button["aria"] or button["title"]):
                findings.error(relation, f"button at line {button['line']} has no accessible name")
        for image in page.images:
            if image["alt"] is None:
                findings.error(relation, f"image at line {image['line']} is missing alt (use alt=\"\" if decorative)")
        for anchor in page.target_blank:
            if "noopener" not in (anchor.get("rel", "") or ""):
                findings.error(relation, f"target=_blank link at line {anchor['line']} lacks rel=noopener")

        # ARIA references and fragment targets.
        available_ids = set(page.ids)
        for attr, ref, line in page.aria_refs:
            if ref not in available_ids:
                findings.error(relation, f"{attr} points at missing id {ref!r} at line {line}")

    # Cross-page link and asset checks.
    for relation, page in sorted(pages.items()):
        for link in page.links:
            href = link["href"]
            if not href:
                findings.error(relation, f"empty href at line {link['line']}")
                continue
            parts = urlsplit(href)
            if parts.scheme in {"mailto", "tel"}:
                if parts.scheme == "mailto" and parts.path.lower() != "yiheng.cao@xjtlu.edu.cn":
                    findings.error(relation, f"unexpected mailto at line {link['line']}: {href!r}")
                continue
            if parts.scheme in {"data", "javascript"}:
                findings.error(relation, f"disallowed scheme at line {link['line']}: {href!r}")
                continue
            if href.startswith("http://"):
                findings.error(relation, f"insecure http link at line {link['line']}: {href!r}")
                continue
            target, fragment, external = link_target(relation, href, base)
            if external:
                continue
            if target is None:
                findings.error(relation, f"link at line {link['line']} resolves outside the project: {href!r}")
                continue
            target_path = ROOT / target
            if not target_path.exists():
                findings.error(relation, f"broken internal link at line {link['line']}: {href!r} -> {target}")
                continue
            if fragment and is_html(target):
                target_page = pages.get(target)
                if target_page is None:
                    findings.error(relation, f"fragment target page is not parsed: {href!r}")
                elif fragment not in set(target_page.ids):
                    findings.error(relation, f"fragment #{fragment} not found in {target} (from line {link['line']})")
        for resource in page.resources:
            url = resource["url"]
            if url.startswith("http://"):
                findings.error(relation, f"insecure {resource['tag']} resource at line {resource['line']}: {url!r}")
                continue
            parts = urlsplit(url)
            if parts.scheme in {"data", "mailto", "tel", "javascript"}:
                continue
            target, _, external = link_target(relation, url, base)
            if external:
                findings.error(relation, f"external resource at line {resource['line']}: {url!r}")
                continue
            if target is None or not (ROOT / target).is_file():
                findings.error(relation, f"missing {resource['tag']} resource at line {resource['line']}: {url!r} -> {target}")


def check_site_files(findings: Findings, profile: dict, pages: dict[str, Page], base: str) -> None:
    css_path = ROOT / "assets/css/style.css"
    js_path = ROOT / "assets/js/site.js"
    css = read_text(css_path)
    js = read_text(js_path)
    if re.search(r"@import\b", css):
        findings.error("assets/css/style.css", "@import is not allowed (no external fonts)")
    if re.search(r"url\(\s*['\"]?https?://", css, re.IGNORECASE):
        findings.error("assets/css/style.css", "external url() found")
    if re.search(r"@font-face\b", css):
        findings.error("assets/css/style.css", "uppercase local font files are not configured; remove @font-face or add fonts")
    if re.search(r"\b(?:fetch|XMLHttpRequest)\s*\(", js):
        findings.error("assets/js/site.js", "unexpected network request")
    if re.search(r"document\.cookie", js):
        findings.warn("assets/js/site.js", "document.cookie is not used; check privacy impact if added")

    og_path = ROOT / "assets/images/og-card.png"
    if og_path.is_file():
        header = og_path.read_bytes()[:24]
        if header[:8] == b"\x89PNG\r\n\x1a\n":
            width, height = struct.unpack(">II", header[16:24])
            if (width, height) != (1200, 630):
                findings.error("assets/images/og-card.png", f"expected 1200x630, found {width}x{height}")
        else:
            findings.error("assets/images/og-card.png", "not a PNG file")

    # Sitemap, robots, .nojekyll.
    try:
        tree = ET.parse(ROOT / "sitemap.xml")
    except ET.ParseError as exc:
        findings.error("sitemap.xml", f"not valid XML: {exc}")
    else:
        namespace = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locs = {node.text for node in tree.findall(".//s:loc", namespace) if node.text}
        expected = {base, base + "pages/about.html", base + "pages/research.html", base + "pages/publications.html", base + "pages/teaching.html", base + "pages/cv.html", base + "pages/contact.html"}
        if locs != expected:
            findings.error("sitemap.xml", f"URL set differs: {sorted(locs ^ expected)}")
    robots = read_text(ROOT / "robots.txt")
    if f"Sitemap: {base}sitemap.xml" not in robots:
        findings.error("robots.txt", "sitemap reference is missing")
    if (ROOT / ".nojekyll").read_text(encoding="utf-8") != "":
        findings.warn(".nojekyll", "file is non-empty; GitHub Pages expects an empty marker file")
    if not (ROOT / "CNAME").exists():
        findings.info("CNAME: absent (no custom domain configured)")

    # Every page in the sitemap must exist and be tested.
    for relation in PAGE_FILES:
        if relation not in pages:
            findings.error(relation, "expected page was not parsed")

    # Extlinks are documented for review; no network requests are made here.
    external = sorted({
        link["href"]
        for page in pages.values()
        for link in page.links
        if link["href"].startswith(("http://", "https://")) and not link["href"].startswith(base)
    })
    findings.info(f"external links in HTML: {len(external)} (manually reviewed, not fetched by this script)")


def check_privacy(findings: Findings, profile: dict) -> None:
    allowed_email = profile["email"].lower()
    scan_roots = [
        ROOT / "index.html",
        ROOT / "404.html",
        ROOT / "README.md",
        ROOT / "AGENTS.md",
        ROOT / "robots.txt",
        ROOT / "sitemap.xml",
        ROOT / ".gitignore",
        ROOT / ".nojekyll",
        ROOT / "downloads" / "README.md",
        ROOT / "assets/js/site.js",
        ROOT / "assets/css/style.css",
        ROOT / "assets/icons/favicon.svg",
        ROOT / "data",
        ROOT / "docs",
        ROOT / "pages",
        ROOT / ".icm",
        ROOT / ".github",
        ROOT / "templates",
        ROOT / "scripts",
    ]
    text_suffixes = {".html", ".json", ".md", ".txt", ".js", ".css", ".svg", ".yml", ".yaml", ".py", ".xml", ""}
    for root in scan_roots:
        paths = [root] if root.is_file() else [p for p in root.rglob("*") if p.is_file()]
        for path in paths:
            if path.suffix.lower() not in text_suffixes:
                continue
            relation = relative_posix(path)
            if path.name == "validate.py":
                # The validator contains only patterns; do not treat its regexes as site content.
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            for match in EMAIL_RE.findall(text):
                if match.lower() != allowed_email:
                    findings.error(relation, f"unexpected email address in public text: {match}")
            for match in MOBILE_RE.findall(text):
                findings.error(relation, f"mobile-number-like string found in public text: {match}")
            for match in LOCAL_PATH_RE.findall(text):
                findings.error(relation, f"local absolute path found in public text: {match}")
            if path.suffix.lower() == ".html":
                for label in PHONE_LABEL_RE.findall(text):
                    findings.error(relation, f"private-information label found in public page: {label}")

    # No source documents, grant applications or unapproved images may be copied into the project.
    forbidden_suffixes = {".pdf", ".docx", ".doc", ".xlsx", ".xls", ".pptx", ".ppt", ".zip", ".rar", ".7z"}
    for path in ROOT.rglob("*"):
        if path.is_file() and path.suffix.lower() in forbidden_suffixes:
            findings.error(relative_posix(path), "document/archive file should not be committed; keep private sources outside the project")
    allowed_images = {"og-card.png", "chibi-mascot.png"}
    for path in (ROOT / "assets/images").glob("*"):
        if path.is_file() and path.name not in allowed_images:
            findings.warn(relative_posix(path), "unexpected image; confirm it is approved for publication")
    findings.info("privacy scan reviewed generated pages, data, docs, scripts, templates and .icm records")


def check_workflow(findings: Findings) -> None:
    workflow = ROOT / ".github/workflows/pages.yml"
    if not workflow.is_file():
        return
    text = workflow.read_text(encoding="utf-8")
    for needle in ("actions/checkout@", "actions/configure-pages@", "actions/upload-pages-artifact@", "actions/deploy-pages@"):
        if needle not in text:
            findings.error(".github/workflows/pages.yml", f"missing workflow step {needle}")
    if "python scripts/build.py" not in text:
        findings.error(".github/workflows/pages.yml", "missing build step")
    if "python scripts/validate.py" not in text:
        findings.error(".github/workflows/pages.yml", "missing validation step")
    if "pages: write" not in text or "id-token: write" not in text:
        findings.error(".github/workflows/pages.yml", "missing Pages permissions")


def main() -> int:
    global ROOT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(ROOT), help="project root (default: this repository)")
    args = parser.parse_args()

    ROOT = Path(args.root).resolve()
    findings = Findings()

    check_required_files(findings)
    profile, _publications, _projects, _teaching = check_data(findings)
    base = site_url(profile)
    pages = parse_pages(findings)
    check_page_metadata(findings, pages, base)
    check_site_files(findings, profile, pages, base)
    check_privacy(findings, profile)
    check_workflow(findings)

    for message in findings.infos:
        print(f"INFO  {message}")
    for message in findings.warnings:
        print(f"WARN  {message}")
    for message in findings.errors:
        print(f"ERROR {message}")
    print()
    print(f"Summary: {len(findings.errors)} error(s), {len(findings.warnings)} warning(s), {len(findings.infos)} info")
    return 1 if findings.errors else 0


if __name__ == "__main__":
    sys.exit(main())
