import json
from playwright.sync_api import sync_playwright

URL = "https://white-cliff-0bca3ed00.1.azurestaticapps.net/"

EMAIL = "admin@gmail.com"
PASSWORD = "password"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # Open website
    page.goto(URL)

    # Login
    page.get_by_label("Email").fill(EMAIL)
    page.get_by_label("Password").fill(PASSWORD)
    page.get_by_role("button", name="Login").click()

    # Wait for dashboard to load
    page.wait_for_timeout(5000)

    elements = []

    locator = page.locator("button, h1, h2, h3, p, a, span")
    count = locator.count()

    for i in range(count):
        try:
            element = locator.nth(i)
            text = element.inner_text().strip()

            if text:
                elements.append({
                    "text": text,
                    "tag": element.evaluate("el => el.tagName")
                })
        except Exception:
            pass

    with open("output/ui_data.json", "w", encoding="utf-8") as f:
        json.dump(elements, f, indent=4)

    print("UI data saved successfully!")
    print(f"Total elements extracted: {len(elements)}")

    browser.close()