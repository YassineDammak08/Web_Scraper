from __future__ import annotations
import csv, json, os

from scraper.config.settings import OUTPUT_CSV, OUTPUT_JSON, OUTPUT_TXT
from scraper.core.extractor import Book
from scraper.errors.exceptions import StorageError


def save_all(books: list[Book]) -> None:
    save_json(books)
    save_csv(books)
    save_txt(books)


def save_json(books: list[Book], path: str = OUTPUT_JSON) -> None:
    _ensure_dir(path)
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(books, f, ensure_ascii=False, indent=2)
    except OSError as exc:
        raise StorageError(path, str(exc)) from exc


def save_csv(books: list[Book], path: str = OUTPUT_CSV) -> None:
    if not books:
        return
    _ensure_dir(path)
    try:
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=books[0].keys())
            writer.writeheader()
            writer.writerows(books)
    except OSError as exc:
        raise StorageError(path, str(exc)) from exc


def save_txt(books: list[Book], path: str = OUTPUT_TXT) -> None:
    _ensure_dir(path)
    try:
        with open(path, "w", encoding="utf-8") as f:
            for i, book in enumerate(books, 1):
                f.write(f"[{i}] {book['title']}\n")
                f.write(f"    Price        : {book['price']}\n")
                f.write(f"    Rating       : {'★' * int(book['rating'])}\n")
                f.write(f"    Availability : {book['availability']}\n\n")
    except OSError as exc:
        raise StorageError(path, str(exc)) from exc


def _ensure_dir(path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)