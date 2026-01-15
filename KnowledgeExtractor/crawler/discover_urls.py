import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from config.settings import BASE_URL, USER_AGENT

HEADERS = {
    "User-Agent": USER_AGENT
}

def is_valid_url(url):
    if not url:
        return False
    if url.startswith(("mailto:", "tel:", "javascript:", "#")):
        return False
    parsed = urlparse(url)
    return parsed.scheme in ("http", "https")

def discover_urls():
    visited = set()
    queue = [BASE_URL]
    urls = []

    while queue:
        current_url = queue.pop(0)

        if current_url in visited:
            continue

        visited.add(current_url)
        urls.append(current_url)

        try:
            response = requests.get(
                current_url,
                headers=HEADERS,
                timeout=20
            )

            if response.status_code != 200:
                continue

            soup = BeautifulSoup(response.text, "lxml")

            for a in soup.find_all("a", href=True):
                href = a.get("href").strip()
                full_url = urljoin(current_url, href)

                if not is_valid_url(full_url):
                    continue

                if full_url.startswith(BASE_URL):
                    if full_url not in visited:
                        queue.append(full_url)

        except Exception:
            continue

    return urls
