import pytest
from scraper.core.parser import parse
from scraper.errors.exceptions import ParseError

def test_parse_valid():
    soup = parse("<html><body><p>OK</p></body></html>")
    assert soup.find("p").text == "OK"

def test_parse_empty():
    with pytest.raises(ParseError, match="empty"):
        parse("   ")

def test_parse_no_body():
    with pytest.raises(ParseError, match="<body>"):
        parse("<html><head></head></html>")