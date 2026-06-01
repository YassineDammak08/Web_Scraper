from scraper.core.cleaner import _clean_price, _clean_rating, _clean_availability, clean

def test_price():
    assert _clean_price("£51.77") == "£51.77"
    assert _clean_price("") == "N/A"

def test_rating_clamp():
    assert _clean_rating("6") == "5"
    assert _clean_rating("bad") == "0"

def test_availability():
    assert _clean_availability("In stock") == "In stock"
    assert _clean_availability("  In   Stock  ") == "In stock"
    assert _clean_availability("") == "Unknown"

def test_clean_full():
    result = clean([{"title": "  Test  ", "price": "£5.00",
                     "rating": "4", "availability": "In stock"}])
    assert result[0]["title"] == "Test"