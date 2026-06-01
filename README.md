# 🕷️ Web Scraper — books.toscrape.com

> A professional, modular Python web scraper that extracts book data from [books.toscrape.com](https://books.toscrape.com/) and exports it to **JSON**, **CSV**, and **TXT** formats.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Tests](https://img.shields.io/badge/Tests-11%20passed-brightgreen?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-success?style=flat-square)

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Project Structure](#-project-structure)
- [Architecture & Data Flow](#-architecture--data-flow)
- [Installation](#-installation)
- [Usage](#-usage)
- [Output Formats](#-output-formats)
- [Module Reference](#-module-reference)
- [Running Tests](#-running-tests)
- [Configuration](#-configuration)
- [Error Handling](#-error-handling)
- [Contributing](#-contributing)

---

## 🔍 Overview

This scraper follows a clean **pipeline architecture** where each stage has a single responsibility:

| Stage | Module | Input | Output |
|---|---|---|---|
| **Fetch** | `fetcher.py` | URL | Raw HTML string |
| **Parse** | `parser.py` | HTML string | BeautifulSoup tree |
| **Extract** | `extractor.py` | BeautifulSoup tree | List of raw books |
| **Clean** | `cleaner.py` | Raw book list | Normalised book list |
| **Store** | `storage.py` | Clean book list | JSON + CSV + TXT files |

**Features:**
- Automatic retry with exponential back-off (up to 3 attempts)
- Offline mode using cached HTML — no internet required
- Custom exception hierarchy for precise error handling
- Full test suite with 11 unit tests
- Clean separation of concerns — every module does one thing

---

## 📁 Project Structure

```
web_scraper/
│
├── scraper/                    # Main package
│   ├── __init__.py
│   │
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py         # URL, headers, paths, timeouts
│   │
│   ├── core/
│   │   ├── __init__.py
│   │   ├── fetcher.py          # HTTP download with retry logic
│   │   ├── parser.py           # HTML → BeautifulSoup object
│   │   ├── extractor.py        # BeautifulSoup → list of books
│   │   ├── cleaner.py          # Normalise raw data
│   │   └── storage.py          # Save to JSON / CSV / TXT
│   │
│   ├── errors/
│   │   ├── __init__.py
│   │   └── exceptions.py       # Custom exception classes
│   │
│   └── cli.py                  # Pipeline orchestrator + CLI args
│
├── data/
│   ├── raw/
│   │   └── sample.html         # Cached HTML (auto-generated on first run)
│   └── output/
│       ├── books.json          # JSON output
│       ├── books.csv           # CSV output
│       └── books.txt           # Human-readable output
│
├── tests/
│   ├── test_parser.py
│   ├── test_extractor.py
│   └── test_cleaner.py
│
├── main.py                     # Entry point
├── requirements.txt
└── README.md
```

---

## 🔄 Architecture & Data Flow

```
┌─────────────┐     URL      ┌─────────────┐    HTML string   ┌─────────────┐
│   main.py   │ ──────────▶  │  fetcher.py │ ───────────────▶ │  parser.py  │
│  (entry pt) │              │  (HTTP req) │                   │  (lxml)     │
└─────────────┘              └─────────────┘                   └──────┬──────┘
                                                                       │
                                                               BeautifulSoup
                                                                       │
                                                               ┌───────▼──────┐
                                                               │ extractor.py │
                                                               │ (CSS selects)│
                                                               └───────┬──────┘
                                                                       │
                                                               list[Book] raw
                                                                       │
                                                               ┌───────▼──────┐
                                                               │  cleaner.py  │
                                                               │  (normalise) │
                                                               └───────┬──────┘
                                                                       │
                                                               list[Book] clean
                                                                       │
                                                               ┌───────▼──────┐
                                                               │  storage.py  │
                                                               │ JSON/CSV/TXT │
                                                               └─────────────┘
```

All errors bubble up through the custom exception hierarchy and are caught once in `cli.py`.

---

## 🚀 Installation

**Prerequisites:** Python 3.10 or higher.

**1 — Clone the repository**
```bash
git clone https://github.com/YassineDammak08/Web_Scraper.git
cd web_scraper
```

**2 — (Optional) Create a virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate        # Linux / macOS
.venv\Scripts\activate           # Windows
```

**3 — Install dependencies**
```bash
pip install -r requirements.txt
```

---

## 💻 Usage

### Live scrape (requires internet)
```bash
python main.py
```

### Offline mode (uses cached HTML from `data/raw/sample.html`)
```bash
python main.py --offline
```

### Expected output
```
[1/4] Téléchargement …
[2/4] Parsing HTML …
[3/4] Extraction & nettoyage …
      → 20 livres trouvés.
[4/4] Sauvegarde …
      → data/output/ (JSON, CSV, TXT)

✅  Terminé !
```

---

## 📦 Output Formats

### `books.json`
```json
[
  {
    "title": "A Light in the Attic",
    "price": "£51.77",
    "rating": "3",
    "availability": "In stock"
  },
  ...
]
```

### `books.csv`
```
title,price,rating,availability
A Light in the Attic,£51.77,3,In stock
Tipping the Velvet,£53.74,1,In stock
...
```

### `books.txt`
```
[1] A Light in the Attic
    Price        : £51.77
    Rating       : ★★★
    Availability : In stock

[2] Tipping the Velvet
    Price        : £53.74
    Rating       : ★
    Availability : In stock
```

---

## 📖 Module Reference

### `scraper/config/settings.py`
Central configuration. Edit this file to change the target URL, HTTP settings, or output paths.

| Constant | Default | Description |
|---|---|---|
| `TARGET_URL` | `https://books.toscrape.com/` | URL to scrape |
| `TIMEOUT` | `10` | HTTP timeout in seconds |
| `MAX_RETRIES` | `3` | Max retry attempts on failure |
| `RAW_HTML_PATH` | `data/raw/sample.html` | Cache path for raw HTML |
| `OUTPUT_JSON` | `data/output/books.json` | JSON output path |
| `OUTPUT_CSV` | `data/output/books.csv` | CSV output path |
| `OUTPUT_TXT` | `data/output/books.txt` | TXT output path |

---

### `scraper/core/fetcher.py`

| Function | Signature | Description |
|---|---|---|
| `fetch` | `(url: str) → str` | Downloads HTML with retry + back-off. Saves raw HTML to disk. |
| `fetch_local` | `(path: str) → str` | Reads cached HTML from disk. Used in offline mode and tests. |

**Retry strategy:** exponential back-off — waits 2s, then 4s between attempts.

---

### `scraper/core/parser.py`

| Function | Signature | Description |
|---|---|---|
| `parse` | `(html: str) → BeautifulSoup` | Parses HTML with lxml. Raises `ParseError` if document is empty or has no `<body>`. |

---

### `scraper/core/extractor.py`

| Function | Signature | Description |
|---|---|---|
| `extract_books` | `(soup: BeautifulSoup) → list[Book]` | Selects all `article.product_pod` elements and extracts book data. |

**Extracted fields per book:**

| Field | CSS Selector | Notes |
|---|---|---|
| `title` | `h3 > a[title]` | Full title from the `title` attribute (not truncated text) |
| `price` | `p.price_color` | Raw price string including currency symbol |
| `rating` | `p.star-rating` | Second CSS class (`"Three"`) converted to integer (`3`) |
| `availability` | `p.availability` | Raw availability text |

---

### `scraper/core/cleaner.py`

| Function | Input | Output | What it does |
|---|---|---|---|
| `_clean_title` | `"  My  Book  "` | `"My Book"` | Collapses internal whitespace |
| `_clean_price` | `"Â£51.77"` | `"£51.77"` | Strips bad encoding, re-adds clean `£` |
| `_clean_rating` | `"6"` | `"5"` | Clamps value between 0 and 5 |
| `_clean_availability` | `"  In   Stock  "` | `"In stock"` | Normalises to `"In stock"` or `"Out of stock"` |

---

### `scraper/errors/exceptions.py`

```
ScraperError (base)
├── FetchError(url, reason)      → HTTP or file read failure
├── ParseError(detail)           → Empty / malformed HTML
└── StorageError(path, reason)   → File write failure
```

All exceptions inherit from `ScraperError`, so a single `except ScraperError` in `cli.py` catches everything.

---

## 🧪 Running Tests

```bash
pip install pytest
pytest tests/ -v
```

Expected result:
```
tests/test_cleaner.py::test_clean_price_strips_currency_symbol   PASSED
tests/test_cleaner.py::test_clean_price_handles_missing          PASSED
tests/test_cleaner.py::test_clean_rating_clamps_to_0_5           PASSED
tests/test_cleaner.py::test_clean_availability_normalises        PASSED
tests/test_cleaner.py::test_clean_full_record                    PASSED
tests/test_extractor.py::test_extract_single_book                PASSED
tests/test_extractor.py::test_extract_multiple_books             PASSED
tests/test_extractor.py::test_extract_no_articles_raises         PASSED
tests/test_parser.py::test_parse_valid_html_returns_soup         PASSED
tests/test_parser.py::test_parse_empty_html_raises               PASSED
tests/test_parser.py::test_parse_no_body_raises                  PASSED

11 passed in 0.10s
```

### Test coverage by module

| Test file | Module tested | Scenarios covered |
|---|---|---|
| `test_parser.py` | `parser.py` | Valid HTML, empty HTML, missing `<body>` |
| `test_extractor.py` | `extractor.py` | Single book, multiple books, no articles |
| `test_cleaner.py` | `cleaner.py` | Price encoding, rating clamping, availability normalisation |

---

## ⚙️ Configuration

To scrape a different site, update `settings.py` and rewrite the CSS selectors in `extractor.py`. Everything else (retry logic, cleaning, storage) stays the same.

```python
# settings.py
TARGET_URL = "https://your-target-site.com/"

# extractor.py — adapt selectors to the new site's HTML structure
def _get_title(article) -> str:
    tag = article.select_one("your-selector-here")
    ...
```

---

## ❌ Error Handling

All errors are caught at the top level in `cli.py` and display a clean message:

```
❌  Erreur : Failed to fetch 'https://books.toscrape.com/': Connection timeout
```

The program exits with code `1` on error (detectable by shell scripts) and code `0` on success.

---

## 📄 Dependencies

| Package | Version | Purpose |
|---|---|---|
| `requests` | 2.31.0 | HTTP requests |
| `beautifulsoup4` | 4.12.3 | HTML parsing |
| `lxml` | 5.2.1 | Fast HTML parser backend for BeautifulSoup |

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Commit your changes: `git commit -m "Add my feature"`
4. Push to the branch: `git push origin feature/my-feature`
5. Open a Pull Request

Please make sure all tests pass before submitting a PR.

---

