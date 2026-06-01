from bs4 import BeautifulSoup
from scraper.errors.exceptions import ParseError


def parse(html: str) -> BeautifulSoup:
    if not html or not html.strip():
        raise ParseError("Received empty HTML document.")

    soup = BeautifulSoup(html, "lxml")

    if soup.body is None:
        raise ParseError("HTML document has no <body> tag.")

    return soup