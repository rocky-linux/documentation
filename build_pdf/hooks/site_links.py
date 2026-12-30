"""MkDocs hook for the PDF books.

A PDF book only contains the pages listed in its nav. A link to another page
(guides, gemstones, another book, ...) has no target in the PDF, so it is
replaced by the address of the page on the documentation website.
"""
import posixpath
import re
from pathlib import Path

LINK = re.compile(r'(<a\b[^>]*?\shref=")([^"#?:]+)(#[^"]*)?(")')
LANGUAGE = re.compile(r"\.([a-z]{2}(?:-[A-Z]{2})?)\.md$")

pages_of_the_book = {}


def on_nav(nav, config, files):
    pages_of_the_book.clear()
    pages_of_the_book.update({p.file.src_uri: p.file for p in nav.pages})


def on_page_content(html, page, config, files):
    if page.file.src_uri not in pages_of_the_book:
        return html

    docs_root = Path(config["docs_dir"]).parent
    books = Path(config["docs_dir"]).name
    site = config["site_url"].rstrip("/")
    source = page.file.src_uri
    language = LANGUAGE.search(source)
    prefix = f"{language.group(1)}/" if language else ""
    sources = {f.url.strip("/"): f.src_uri for f in files.documentation_pages()}

    def website(target):
        path = LANGUAGE.sub(".md", target)[: -len(".md")]
        path = re.sub(r"(^|/)index$", r"\1", path).rstrip("/")
        return f"{site}/{prefix}{path}/"

    def replace(match):
        start, href, anchor, end = match.groups()
        if href.endswith(".md"):
            # MkDocs did not find this page: it is outside of the books
            target = posixpath.normpath(
                posixpath.join(books, posixpath.dirname(source), href)
            )
            if not (docs_root / target).is_file():
                return match.group(0)
            address = website(target)
        else:
            url = posixpath.normpath(posixpath.join(page.url, href))
            target = sources.get(url)
            if target is None or target in pages_of_the_book:
                return match.group(0)
            translated = target[: -len("md")] + f"{prefix.rstrip('/')}.md"
            if translated in pages_of_the_book:
                address = pages_of_the_book[translated].url_relative_to(page.file)
            else:
                address = website(f"{books}/{target}")
        return f"{start}{address}{anchor or ''}{end}"

    return LINK.sub(replace, html)
