from playwright.sync_api import sync_playwright
from pages.dashboard_page import DashboardPage

def test_add_and_edit():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://example.com/dashboard")

        dashboard = DashboardPage(page)
        dashboard.click_add()
        page.fill("#name", "New Item")
        page.click("#save")

        dashboard.click_edit()
        page.fill("#name", "Updated Item")
        page.click("#save")

        assert page.is_visible("text=Updated Item")

        browser.close()
