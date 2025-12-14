from playwright.sync_api import sync_playwright
from pages.dashboard_page import DashboardPage

def test_search():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://opensource-demo.orangehrmlive.com/dashboard")

        dashboard = DashboardPage(page)
        dashboard.search("Test Item")

        assert page.is_visible("text=Test Item")

        browser.close()

