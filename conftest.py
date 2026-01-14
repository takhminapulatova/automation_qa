import pytest
from playwright.sync_api import sync_playwright
import os
from datetime import datetime


@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        #headless=False  # local debugging
        #headless=True   # CI headless mode
        #page = browser.new_page()
        context = browser.new_context(record_video_dir="videos/")
        page = context.new_page()
        yield page
        context.close()
        browser.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    result = outcome.get_result()

    if result.when == "call" and result.failed:
        page = item.funcargs.get("page")
        if page:
            os.makedirs("screenshots", exist_ok=True)
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            screenshot_path = f"screenshots/{item.name}_{timestamp}.png"
            page.screenshot(path = screenshot_path)
            print(f"\n📸 Screenshot saved: {screenshot_path}")