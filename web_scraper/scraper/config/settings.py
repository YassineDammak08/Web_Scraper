TARGET_URL = "https://books.toscrape.com/"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0 Safari/537.36"
    )
}
TIMEOUT    = 10
MAX_RETRIES = 3

RAW_HTML_PATH = "data/raw/sample.html"
OUTPUT_JSON   = "data/output/books.json"
OUTPUT_CSV    = "data/output/books.csv"
OUTPUT_TXT    = "data/output/books.txt"