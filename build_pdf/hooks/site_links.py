"""MkDocs hook for the PDF books.

A PDF book only contains the pages of docs/books. A relative link to another
part of the documentation (guides, gemstones, ...) has no target in the PDF,
so it is replaced by the address of the page on the documentation website.
"""
import posixpath
import re
from pathlib import Path

LINK = re.compile(r'(<a\b[^>]*?\shref=")([^"#?:]+\.md)(#[^"]*)?(")')
LANGUAGE = re.compile(r"\.([a-z]{2}(?:-[A-Z]{2})?)\.md$")


def on_page_content(html, page, config, files):
    docs_root = Path(config["docs_dir"]).parent
    books = Path(config["docs_dir"]).name
    source = page.file.src_uri
    language = LANGUAGE.search(source)
    prefix = f"{language.group(1)}/" if language else ""

    def to_website(match):
        start, href, anchor, end = match.groups()
        target = posixpath.normpath(
            posixpath.join(books, posixpath.dirname(source), href)
        )
        inside_books = target.startswith(f"{books}/")
        if inside_books or not (docs_root / target).is_file():
            return match.group(0)
        path = re.sub(r"(^|/)index$", r"\1", target[: -len(".md")])
        path = path.rstrip("/") + "/"
        site = config["site_url"].rstrip("/")
        return f"{start}{site}/{prefix}{path}{anchor or ''}{end}"

    return LINK.sub(to_website, html)
