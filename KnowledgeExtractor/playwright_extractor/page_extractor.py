from playwright.sync_api import sync_playwright


def extract_page_text(url, timeout=20000):
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=[
                "--disable-blink-features=AutomationControlled",
                "--no-sandbox",
                "--disable-dev-shm-usage"
            ]
        )

        context = browser.new_context(
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/121.0.0.0 Safari/537.36"
            ),
            viewport={"width": 1366, "height": 768},
            locale="en-US"
        )

        page = context.new_page()

        try:
            page.goto(url, wait_until="domcontentloaded", timeout=timeout)

            # Wait for JS-rendered content
            page.wait_for_timeout(3000)

            # Remove webdriver flag
            page.add_init_script("""
                Object.defineProperty(navigator, 'webdriver', {
                    get: () => undefined
                });
            """)

            text = page.evaluate("""
                () => document.body.innerText
            """)

            browser.close()
            return text.strip()

        except Exception as e:
            browser.close()
            return f"[ERROR] {e}"
