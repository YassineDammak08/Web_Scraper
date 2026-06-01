class ScraperError(Exception):
    """Exception de base."""

class FetchError(ScraperError):
    def __init__(self, url: str, reason: str):
        self.url = url
        super().__init__(f"Failed to fetch '{url}': {reason}")

class ParseError(ScraperError):
    def __init__(self, detail: str):
        super().__init__(f"Parse error: {detail}")

class StorageError(ScraperError):
    def __init__(self, path: str, reason: str):
        self.path = path
        super().__init__(f"Cannot write to '{path}': {reason}")