import time
import requests

from scraper.config.settings import HEADERS, TIMEOUT, MAX_RETRIES, RAW_HTML_PATH
from scraper.errors.exceptions import FetchError


def fetch(url: str) -> str:
    last_exc = None

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
            response.raise_for_status()
            html = response.text

            with open(RAW_HTML_PATH, "w", encoding="utf-8") as f:
                f.write(html)

            return html

        except requests.RequestException as exc:
            last_exc = exc
            if attempt < MAX_RETRIES:
                time.sleep(2 ** attempt)

    raise FetchError(url, str(last_exc))


def fetch_local(path: str = RAW_HTML_PATH) -> str:
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except OSError as exc:
        raise FetchError(path, str(exc)) from exc