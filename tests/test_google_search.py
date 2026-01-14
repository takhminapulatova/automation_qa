import pytest
pytest.skip("Google blocks automation with CAPTCHA", allow_module_level=True)

from pages.google_page import GooglePage

def test_google_search(page):
    google = GooglePage(page)
    google.open()
    google.search("Playwright Python")
     
    assert "laywright Python" in google.first_result_text()



































# from playwright.sync_api import sync_playwright

# def test_google_search():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         page = browser.new_page()
        
#         page.goto("https://www.google.com/ncr")

#         # Wait until search box is ready
#         page.wait_for_selector("textarea[name='q']", state="visible")


#         # Accept cookies if popup exists
#         # try:
#         #     page.click("text='I agree'", timeout=3000)  # for EU users
#         # except:
#         #     pass  # popup did not appear
        
#         # Wait for search box to be visible
#         # page.wait_for_selector("input[name='q']", timeout=10000)

#         # Fill search box
#         page.fill("textarea[name='q']", "Playwright Python")

#         # Press Enter
#         page.press("textarea[name='q']", "Enter")

#         # Wait for results to load
#         page.wait_for_selector("h3")

#         # Check if first result contains "Playwright"
#         first_result = page.text_content("h3")
#         assert "Playwright" in first_result

#         browser.close()