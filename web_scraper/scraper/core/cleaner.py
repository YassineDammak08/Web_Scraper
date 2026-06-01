from __future__ import annotations
import re
from scraper.core.extractor import Book


def clean(books: list[Book]) -> list[Book]:
    return [_clean_one(b) for b in books]


def _clean_one(book: Book) -> Book:
    return {
        "title":        _clean_title(book.get("title", "")),
        "price":        _clean_price(book.get("price", "")),
        "rating":       _clean_rating(book.get("rating", "0")),
        "availability": _clean_availability(book.get("availability", "")),
    }


def _clean_title(raw: str) -> str:
    return re.sub(r"\s+", " ", raw).strip()


def _clean_price(raw: str) -> str:
    digits = re.sub(r"[^\d.]", "", raw)
    return f"£{digits}" if digits else "N/A"


def _clean_rating(raw: str) -> str:
    try:
        return str(max(0, min(5, int(raw))))
    except (ValueError, TypeError):
        return "0"


def _clean_availability(raw: str) -> str:
    normalised = re.sub(r"\s+", " ", raw).strip().lower()
    if "in stock" in normalised:
        return "In stock"
    if "out" in normalised:
        return "Out of stock"
    return re.sub(r"\s+", " ", raw).strip() or "Unknown"