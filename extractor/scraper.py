from playwright.sync_api import sync_playwright

URL = "https://white-cliff-0bca3ed00.1.azurestaticapps.net/"

EMAIL = "admin@gmail.com"
PASSWORD = "password"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page(viewport={"width": 1440, "height": 900})

    # Open website
    page.goto(URL)

    # Login
    page.get_by_label("Email").fill(EMAIL)
    page.get_by_label("Password").fill(PASSWORD)
    page.get_by_role("button", name="Login").click()

    # Wait for dashboard
    page.wait_for_timeout(5000)

    # Dashboard Screenshot
    page.screenshot(path="screenshots/dashboard.png", full_page=True)

    # My Applications
    page.get_by_text("My Applications").first.click()
    page.wait_for_timeout(3000)
    page.screenshot(path="screenshots/my_applications.png", full_page=True)

    # Facilities
    page.get_by_text("Facilities").first.click()
    page.wait_for_timeout(3000)
    page.screenshot(path="screenshots/facilities.png", full_page=True)

    # Action Items
    page.get_by_text("Action Items").first.click()
    page.wait_for_timeout(3000)
    page.screenshot(path="screenshots/action_items.png", full_page=True)

    print("✅ All screenshots captured successfully!")

    browser.close()