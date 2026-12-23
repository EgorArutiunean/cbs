#!/usr/bin/env python3
"""Validate the static CBS R0 tree with Python's standard library."""

import argparse
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
from urllib.parse import urljoin, urlsplit

LANGUAGES = {"en": "en", "ru": "ru", "zh": "zh-CN"}
CONTACT_LABELS = {"en": "Email CBS", "ru": "Написать CBS", "zh": "给 CBS 发邮件"}
HERO_LABELS = {"en": ("Purchase products", "Offer products"), "ru": ("Закупить продукцию", "Предложить продукцию"), "zh": ("采购产品", "供应产品")}
ORIGIN = "https://cbs-preview.invalid/cbs/"

class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.tags = []
        self.feed(source)

    def handle_starttag(self, tag, attributes):
        self.tags.append((tag, dict(attributes)))

    def attributes(self, tag):
        return [attrs for name, attrs in self.tags if name == tag]

def check(site):
    pages = sorted(site.rglob("*.html"))
    if len(pages) != 40:
        raise ValueError(f"Expected 40 HTML pages, found {len(pages)}")
    parsed = {p:Page(p.read_text(encoding="utf-8")) for p in pages}
    all_emails = set()
    for path, page in parsed.items():
        relative = path.relative_to(site)
        parts = relative.parts
        locale = "en" if len(parts) == 1 else parts[0]
        section = parts[1] if len(parts) == 3 else None
        html_lang = page.attributes("html")[0].get("lang")
        assert html_lang == LANGUAGES[locale], path
        assert not page.attributes("form"), path
        assert all("data-form" not in attrs for _,attrs in page.tags), path
        assert len(page.attributes("h1")) == 1, path
        assert not any(
            tag == "a" and "category-item" in attrs.get("class", "").split()
            for tag, attrs in page.tags
        ), path
        if len(parts) in (1, 2):
            assert path.read_text(encoding="utf-8").count('class="hero-buttons"') == 1, path
            hero = path.read_text(encoding="utf-8").split('class="hero-buttons"', 1)[1].split("</div>", 1)[0]
            links = re.findall(r'<a class="[^"]*" href="([^"]+)">([^<]+)</a>', hero)
            prefix = "en/" if len(parts) == 1 else ""
            assert links == [
                (prefix + "buyers/index.html", HERO_LABELS[locale][0]),
                (prefix + "suppliers/index.html", HERO_LABELS[locale][1]),
            ], (path, links)
        email_links = [a["href"] for a in page.attributes("a") if a.get("href","").startswith("mailto:")]
        assert email_links and CONTACT_LABELS[locale] in path.read_text(encoding="utf-8"), path
        all_emails.update(email_links)
        translations = {a["hreflang"]:a["href"] for a in page.attributes("a") if "hreflang" in a}
        assert set(translations) == set(LANGUAGES.values()), (path,translations)
        current_url = ORIGIN + relative.as_posix()
        for language, code in LANGUAGES.items():
            target = f"{language}/{section}/index.html" if section else f"{language}/index.html"
            assert urljoin(current_url,translations[code]) == ORIGIN + target, (path,code)
        for _, attrs in page.tags:
            for attribute in ("href","src"):
                reference=attrs.get(attribute)
                if not reference or urlsplit(reference).scheme or reference.startswith("//"):
                    continue
                url=urlsplit(urljoin(current_url,reference))
                assert url.path.startswith("/cbs/"), (path,reference)
                target=site/url.path.removeprefix("/cbs/")
                if target.is_dir():
                    target/="index.html"
                assert target.is_file(), (path,reference)
                if url.fragment and target in parsed:
                    assert any(a.get("id")==url.fragment for _,a in parsed[target].tags), (path,reference)
        robots = [a["content"] for a in page.attributes("meta") if a.get("name")=="robots"]
        assert robots == ["noindex,nofollow"], (path,robots)
    assert len(all_emails)==1, all_emails
    for js in sorted(site.rglob("*.js")):
        content=js.read_text(encoding="utf-8")
        assert not re.search(r"Formspree|CBS_FORM_ID|fetch\s*\(|XMLHttpRequest",content,re.IGNORECASE), js
        subprocess.run(["node","--check",str(js)],check=True)
    print(f"PASS: {len(pages)} HTML pages, local links and anchors, language routes, one mail destination, no web forms, noindex.")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site",nargs="?",type=Path,default=Path(__file__).resolve().parents[1]/"public-site")
    check(parser.parse_args().site.resolve())

if __name__=="__main__":
    main()
