import json
from pathlib import Path

SITE_FILE = Path("config/sites/srmist.json")

with open(SITE_FILE, "r", encoding="utf-8") as f:
    SITE_CONFIG = json.load(f)

BASE_URL = SITE_CONFIG["base_url"]
SITEMAP_INDEX = SITE_CONFIG["sitemap_index"]
CRAWL_DELAY = SITE_CONFIG.get("crawl_delay", 1.0)
MAX_PAGES = SITE_CONFIG.get("max_pages", 5000)

USER_AGENT = "Generic-SLM-Extractor/1.0"