import requests
import xml.etree.ElementTree as ET

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/121.0.0.0 Safari/537.36"
    ),
    "Accept": "application/xml,text/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Connection": "keep-alive"
}

NS = {"ns": "http://www.sitemaps.org/schemas/sitemap/0.9"}


def parse_sitemap_index(index_url):
    """
    Aggressive sitemap index fetch.
    Never crashes. Returns best-effort sitemap URLs.
    """

    try:
        r = requests.get(
            index_url,
            headers=HEADERS,
            timeout=15,
            verify=False
        )

        # Even if 403/405, sometimes body is returned
        if r.text:
            root = ET.fromstring(r.text.encode("utf-8"))

            sitemap_urls = []
            for sitemap in root.findall("ns:sitemap", NS):
                loc = sitemap.find("ns:loc", NS)
                if loc is not None:
                    sitemap_urls.append(loc.text.strip())

            if sitemap_urls:
                return sitemap_urls

    except Exception:
        pass

    # 🔥 FALLBACK — HARD GUARANTEED SITEMAPS (KNOWN)
    return [
        "https://www.srmist.edu.in/post-sitemap.xml",
        "https://www.srmist.edu.in/post-sitemap2.xml",
        "https://www.srmist.edu.in/page-sitemap.xml",
        "https://www.srmist.edu.in/program_cpt-sitemap.xml",
        "https://www.srmist.edu.in/lab_cpt-sitemap.xml",
        "https://www.srmist.edu.in/faculties-sitemap.xml",
        "https://www.srmist.edu.in/faculties-sitemap2.xml",
        "https://www.srmist.edu.in/faculties-sitemap3.xml",
        "https://www.srmist.edu.in/department-sitemap.xml",
        "https://www.srmist.edu.in/college_cpt-sitemap.xml",
        "https://www.srmist.edu.in/events-sitemap.xml",
        "https://www.srmist.edu.in/events-sitemap2.xml",
        "https://www.srmist.edu.in/events-sitemap3.xml",
        "https://www.srmist.edu.in/post-archive-sitemap.xml",
        "https://www.srmist.edu.in/category-sitemap.xml",
    ]


def parse_sitemap(sitemap_url):
    """
    Aggressive sitemap URL extraction.
    Never crashes.
    """

    urls = []

    try:
        r = requests.get(
            sitemap_url,
            headers=HEADERS,
            timeout=15,
            verify=False
        )

        if not r.text:
            return urls

        root = ET.fromstring(r.text.encode("utf-8"))

        for url in root.findall("ns:url", NS):
            loc = url.find("ns:loc", NS)
            if loc is not None:
                urls.append(loc.text.strip())

    except Exception:
        return urls

    return urls
