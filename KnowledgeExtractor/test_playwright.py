from playwright_extractor.page_extractor import extract_page_text

url = "https://www.srmist.edu.in/admissions"
text = extract_page_text(url)

print(text[:1000])
