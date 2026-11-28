"""Check the generated academic pages, navigation assets and sitemap."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree
import sys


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
        if tag in {"a", "link", "img", "iframe", "script"}:
            target = data.get("href", data.get("src"))
            if target:
                self.links.append(target)
        if tag == "img" and "alt" not in data:
            raise AssertionError("image missing alternate text")

    def handle_data(self, data):
        self.text.append(data)


def find_page(site, route):
    target = site / route.lstrip("/")
    return target / "index.html" if target.is_dir() else target


def main(site):
    routes = {"/", "/projects/", "/cv/", "/contact/"}
    project_files = sorted((site / "projects").rglob("index.html"))
    for file in project_files:
        route = "/" + str(file.parent.relative_to(site)) + "/"
        routes.add(route)
    # al-folio/Jekyll may use .html permalinks for collection items.
    routes |= {"/" + str(p.relative_to(site)) for p in (site / "projects").glob("*.html") if p.name != "index.html"}
    assert len(routes) == 7, f"Unexpected academic routes: {sorted(routes)}"
    for route in sorted(routes):
        parser = Page()
        parser.feed(find_page(site, route).read_text())
        assert not any("Albert Einstein" in value or "project 1" in value.lower()
                       for value in parser.text if len(value) < 1000), route
        if route == "/":
            assert parser.meta.get("og:title"), "Open Graph title required"
            assert parser.meta.get("description"), "Page description required"
            assert any("February 2027" in value for value in parser.text)
        for link in parser.links:
            target = urlsplit(link)
            if target.scheme or target.netloc or not target.path or not target.path.startswith("/"):
                continue
            assert find_page(site, unquote(target.path)).is_file(), f"{route} links to missing {link}"
    sitemap = ElementTree.parse(site / "sitemap.xml")
    locations = [node.text for node in sitemap.findall(".//{*}loc")]
    assert "https://joseph9464.github.io/" in locations
    assert not any("/blog/" in url or "/publications/" in url or "einstein" in url.lower()
                   for url in locations)
    assert (site / "assets/pdf/CV_Obafemi_Joseph_ALLAGBE.pdf").is_file()
    assert (site / "assets/img/joseph_portrait.jpg").is_file()
    print(f"Validated {len(routes)} academic pages, referenced root-relative assets and sitemap.")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
