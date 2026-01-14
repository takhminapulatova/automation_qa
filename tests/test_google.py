from pages.google_page import GooglePage
import pytest

@pytest.mark.smoke
def test_open_google(page):
    google = GooglePage(page)
    google.open()

    assert "Google" in page.title()



































# from playwright.sync_api import sync_playwright

# def test_open_google():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         page = browser.new_page()
#         page.goto("https://www.google.com")
#         assert "Google" in page.title()
#         browser.close()
