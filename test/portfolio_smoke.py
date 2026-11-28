"""Check generated academic pages, local links, contact information and assets."""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree

ORIGIN = "https://joseph9464.github.io"
ROUTES = (
    "/", "/projects/", "/cv/", "/contact/",
    "/projects/robust-resource-allocation/",
    "/projects/large-scale-optimization/",
    "/projects/smartroute-ai/",
)
CV = Path("assets/pdf/CV_Obafemi_Joseph_ALLAGBE.pdf")
PORTRAIT = Path("assets/img/joseph_portrait.jpg")
SOURCE = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
        self.meta = {}
        self.text = []

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if "id" in data:
            self.ids.add(data["id"])
        if tag == "meta":
            self.meta[data.get("property", data.get("name"))] = data.get("content")
        if tag in {"a", "link", "img", "iframe", "script", "source"}:
            target = data.get("href", data.get("src"))
            if target:
                self.links.append(target)
        srcset = data.get("srcset", "")
        if srcset and not srcset.startswith("data:"):
            self.links.extend(item.split()[0] for item in srcset.split(",") if item.strip())
        if tag == "img" and "alt" not in data:
            raise AssertionError("image missing alternate text")

    def handle_data(self, data):
        self.text.append(data)


def find_page(site, route):
    target = site / unquote(route).lstrip("/")
    return target / "index.html" if target.is_dir() else target


def check_links(site, route, page, parsed):
    for link in page.links:
        target = urlsplit(urljoin(ORIGIN + route, link))
        if target.scheme not in {"http", "https"} or target.netloc != urlsplit(ORIGIN).netloc:
            continue
        file = find_page(site, target.path)
        assert file.is_file(), f"{route} links to missing {target.path}"
        if target.fragment and file.suffix == ".html":
            if file not in parsed:
                parsed[file] = Page()
                parsed[file].feed(file.read_text())
            assert unquote(target.fragment) in parsed[file].ids, f"{route} links to missing anchor {link}"


def main(site):
    parsed = {}
    for route in ROUTES:
        file = find_page(site, route)
        page = parsed[file] = Page()
        page.feed(file.read_text())
        assert not any(
            "Albert Einstein" in value or "project 1" in value.lower()
            for value in page.text if len(value) < 1000
        ), route
        check_links(site, route, page, parsed)

    home = parsed[find_page(site, "/")]
    assert home.meta.get("og:title"), "Open Graph title required"
    assert home.meta.get("description"), "Page description required"
    assert any("February 2027" in value for value in home.text)
    configured = re.search(r"^email:\s*(\S+)", (SOURCE / "_data/socials.yml").read_text(), re.MULTILINE)
    assert configured, "Missing configured email"
    email = configured[1].strip("'\"")
    assert re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email), "Invalid configured email"
    contact = parsed[find_page(site, "/contact/")]
    assert "mailto:" + email in map(unquote, contact.links), "Contact email differs from configuration"

    sitemap = ElementTree.parse(site / "sitemap.xml")
    locations = {node.text for node in sitemap.findall(".//{*}loc")}
    assert {ORIGIN + route for route in ROUTES} <= locations, "Academic route missing from sitemap"
    assert not any("/blog/" in url or "/publications/" in url or "einstein" in url.lower()
                   for url in locations)
    pdf = (site / CV).read_bytes()
    assert pdf.startswith(b"%PDF-") and b"%%EOF" in pdf[-1024:], "Invalid published CV PDF"
    assert pdf == (SOURCE / CV).read_bytes(), "Published CV differs from source"
    assert (site / PORTRAIT).is_file()
    print(f"Validated {len(ROUTES)} academic pages, links and anchors, sitemap, CV and contact email.")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
