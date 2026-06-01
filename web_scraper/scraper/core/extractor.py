from __future__ import annotations
from bs4 import BeautifulSoup
from scraper.errors.exceptions import ParseError

Book = dict[str, str]

_WORD_TO_INT = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
}


def extract_books(soup: BeautifulSoup) -> list[Book]:
    articles = soup.select("article.product_pod")
    if not articles:
        raise ParseError("No book articles found — page structure may have changed.")

    return [_extract_one(a) for a in articles]


def _extract_one(article) -> Book:
    return {
        "title":        _get_title(article),
        "price":        _get_price(article),
        "rating":       str(_get_rating(article)),
        "availability": _get_availability(article),
    }


def _get_title(article) -> str:
    tag = article.select_one("h3 > a")
    return tag["title"].strip() if tag and tag.get("title") else "N/A"


def _get_price(article) -> str:
    tag = article.select_one("p.price_color")
    return tag.get_text(strip=True) if tag else "N/A"


def _get_rating(article) -> int:
    tag = article.select_one("p.star-rating")
    if not tag:
        return 0
    word = (tag.get("class", ["", ""])[1]).lower()
    return _WORD_TO_INT.get(word, 0)


def _get_availability(article) -> str:
    tag = article.select_one("p.availability")
    return tag.get_text(strip=True) if tag else "N/A"