from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from utils.config import BASE_URL, USERNAME, PASSWORD

def test_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login = LoginPage(page)
        login.open(BASE_URL)
        login.login(USERNAME, PASSWORD)

        assert page.url != BASE_URL

        browser.close()

