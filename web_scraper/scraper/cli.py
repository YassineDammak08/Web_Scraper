import argparse, sys

from scraper.config.settings import TARGET_URL
from scraper.core.fetcher import fetch, fetch_local
from scraper.core.parser import parse
from scraper.core.extractor import extract_books
from scraper.core.cleaner import clean
from scraper.core.storage import save_all
from scraper.errors.exceptions import ScraperError


def run(offline: bool = False) -> None:
    try:
        print(f"[1/4] {'Chargement du cache' if offline else 'Téléchargement'} …")
        html = fetch_local() if offline else fetch(TARGET_URL)

        print("[2/4] Parsing HTML …")
        soup = parse(html)

        print("[3/4] Extraction & nettoyage …")
        books = clean(extract_books(soup))
        print(f"      → {len(books)} livres trouvés.")

        print("[4/4] Sauvegarde …")
        save_all(books)
        print("      → data/output/ (JSON, CSV, TXT)")

        print("\n✅  Terminé !")

    except ScraperError as exc:
        print(f"\n❌  Erreur : {exc}", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    p = argparse.ArgumentParser(description="Scrape books.toscrape.com")
    p.add_argument("--offline", action="store_true",
                   help="Utiliser le HTML en cache (sans réseau)")
    args = p.parse_args()
    run(offline=args.offline)


if __name__ == "__main__":
    main()