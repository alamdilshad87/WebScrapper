import os
import json
import time
import requests
import urllib3
from urllib.parse import urlparse

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

from crawler.sitemap_parser import parse_sitemap_index, parse_sitemap
from extractor.html_extractor import extract_html_content
from config.settings import SITEMAP_INDEX, USER_AGENT, CRAWL_DELAY, MAX_PAGES

# ---------- CONFIG ----------
HEADERS = {
    "User-Agent": USER_AGENT,
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Connection": "keep-alive",
}

DATA_DIR = "data/pages"
os.makedirs(DATA_DIR, exist_ok=True)

SESSION = requests.Session()
SESSION.headers.update(HEADERS)

# ---------- HELPERS ----------
def try_fetch(url):
    """
    Try very hard to fetch something useful from the URL.
    Returns (response_text, final_url) or (None, None)
    """

    attempts = [
        url,
        url.rstrip("/"),
        url.rstrip("/") + "/",
    ]

    for attempt in attempts:
        try:
            r = SESSION.get(
                attempt,
                timeout=10,
                verify=False,
                allow_redirects=True
            )

            # Accept ANY non-error response
            if r.status_code < 400:
                content_type = r.headers.get("Content-Type", "")
                if "text/html" in content_type:
                    return r.text, r.url
                else:
                    # Save non-html later if needed
                    return None, r.url

        except requests.exceptions.RequestException:
            continue

    return None, None


# ---------- MAIN ----------
def main():
    print("[INFO] Loading sitemap index...")
    sitemap_urls = parse_sitemap_index(SITEMAP_INDEX)
    print(f"[INFO] Found {len(sitemap_urls)} sitemaps")

    print("[INFO] Expanding sitemap URLs...")
    all_urls = []
    for sm in sitemap_urls:
        try:
            all_urls.extend(parse_sitemap(sm))
        except Exception as e:
            print(f"[WARN] Sitemap failed: {sm}")

    # Deduplicate + cap
    all_urls = list(dict.fromkeys(all_urls))[:MAX_PAGES]
    total = len(all_urls)
    print(f"[INFO] Total URLs queued: {total}")

    saved = 0
    failed = 0

    for idx, url in enumerate(all_urls, start=1):
        print(f"[FETCHING {idx}/{total}] {url}")

        html, final_url = try_fetch(url)

        if html:
            try:
                content = extract_html_content(html)

                # Save even if content is partially empty
                output = {
                    "source_url": url,
                    "final_url": final_url,
                    "content": content
                }

                with open(f"{DATA_DIR}/page_{idx}.json", "w", encoding="utf-8") as f:
                    json.dump(output, f, ensure_ascii=False, indent=2)

                print(f"[SAVED] {final_url}")
                saved += 1

            except Exception as e:
                print(f"[PARSE FAILED] {url}")
                failed += 1
        else:
            print(f"[NO HTML] {url}")
            failed += 1

        time.sleep(CRAWL_DELAY)

    print("\n========== SUMMARY ==========")
    print(f"Total URLs attempted : {total}")
    print(f"Pages saved          : {saved}")
    print(f"Failed / blocked     : {failed}")
    print("Extraction complete.")


if __name__ == "__main__":
    main()
