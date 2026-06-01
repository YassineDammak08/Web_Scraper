import pytest
from bs4 import BeautifulSoup
from scraper.core.extractor import extract_books
from scraper.errors.exceptions import ParseError

def _make_soup(rating="Three", title="Mon Livre", price="£9.99", avail="In stock"):
    html = f"""<html><body>
    <article class="product_pod">
        <h3><a href="#" title="{title}">{title}</a></h3>
        <p class="star-rating {rating}"></p>
        <p class="price_color">{price}</p>
        <p class="availability">{avail}</p>
    </article></body></html>"""
    return BeautifulSoup(html, "lxml")

def test_extract_one_book():
    books = extract_books(_make_soup())
    assert books[0]["title"] == "Mon Livre"
    assert books[0]["rating"] == "3"

def test_no_articles_raises():
    soup = BeautifulSoup("<html><body><div>rien</div></body></html>", "lxml")
    with pytest.raises(ParseError):
        extract_books(soup)