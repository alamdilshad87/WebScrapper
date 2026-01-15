from bs4 import BeautifulSoup

def extract_html_content(html):
    soup = BeautifulSoup(html, "lxml")

    # Remove noise
    for tag in soup(["script", "style", "nav", "footer"]):
        tag.decompose()

    return {
        "title": soup.title.text.strip() if soup.title else "",
        "h1": [h.text.strip() for h in soup.find_all("h1")],
        "h2": [h.text.strip() for h in soup.find_all("h2")],
        "paragraphs": [
            p.text.strip()
            for p in soup.find_all("p")
            if len(p.text.strip()) > 40
        ]
    }