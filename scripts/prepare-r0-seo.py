#!/usr/bin/env python3
"""Export a local SEO preview of CBS R0, retaining noindex on every page."""

import argparse
from html import escape
from pathlib import Path
from shutil import copytree
from urllib.parse import urlsplit
from xml.etree import ElementTree

LANGUAGES = {"en": "en", "ru": "ru", "zh": "zh-CN"}

def prepare(source, destination, origin):
    parsed = urlsplit(origin)
    if (parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password
        or parsed.path not in ("", "/") or parsed.query or parsed.fragment):
        raise ValueError("Use an HTTPS origin without a path, credentials, query or fragment.")
    if destination.is_relative_to(source) or destination.is_relative_to(source.parent):
        raise ValueError("Choose an export directory outside the source checkout.")
    origin=origin.rstrip("/")
    pages = sorted(source.glob("**/index.html"))
    expected = {p.relative_to(source).as_posix() for p in pages}
    sections={path.removeprefix("en/") for path in expected if path.startswith("en/")}
    groups={f"{lang}/{section}" for lang in LANGUAGES for section in sections}
    if len(groups)!=39 or expected!=groups|{"index.html"}:
        raise ValueError("Expected a root entry and 13 complete groups of three language pages.")
    copytree(source,destination)
    sitemap=ElementTree.Element("urlset",xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for path in sorted(expected):
        relative = path.removesuffix("index.html")
        pieces=relative.split("/",1)
        lang, section=pieces if len(pieces)==2 else ("en","")
        canonical=f"{origin}/{lang}/{section}"
        alternate={code:f"{origin}/{key}/{section}" for key,code in LANGUAGES.items()}
        alternate["x-default"]=f"{origin}/en/{section}"
        links=[f'<link rel="canonical" href="{escape(canonical,quote=True)}">']
        links.extend(f'<link rel="alternate" hreflang="{code}" href="{escape(url,quote=True)}">'
                     for code,url in alternate.items())
        file=destination/path
        html=file.read_text(encoding="utf-8")
        if html.count("</head>")!=1 or 'content="noindex,nofollow"' not in html:
            raise ValueError(f"Missing expected preview markers in {path}")
        file.write_text(html.replace("</head>","\n"+"\n".join(links)+"\n</head>"),encoding="utf-8")
        if path!="index.html":
            loc=ElementTree.SubElement(ElementTree.SubElement(sitemap,"url"),"loc")
            loc.text=canonical
    ElementTree.indent(sitemap)
    ElementTree.ElementTree(sitemap).write(destination/"sitemap.xml",encoding="utf-8",xml_declaration=True)
    (destination/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {origin}/sitemap.xml\n",encoding="utf-8")
    print(f"SEO preview at {destination}: 39 sitemap URLs. noindex retained on all 40 pages.")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    source=Path(__file__).resolve().parents[1]/"public-site"
    parser.add_argument("destination",type=Path)
    parser.add_argument("--origin",required=True)
    args=parser.parse_args()
    prepare(source,args.destination.resolve(),args.origin)

if __name__=="__main__":
    main()
