from pages.demoqa_textbox_page import DemoQATextBoxPage
import pytest

@pytest.mark.regression
def test_submit_text_box_form(page):
    text_box = DemoQATextBoxPage(page)

    text_box.open()
    text_box.fill_form(
        name="Hokens",
        email="test@example.com",
        current_addr="New York",
        permanent_addr="USA"
    )
    text_box.submit()

    assert "Hokens" in text_box.get_output_text()
















# from playwright.sync_api import sync_playwright

# def test_demoqa_form(page):
        
#         page.goto("https://demoqa.com/text-box")

#         # Fill the form
#         page.fill("#userName", "Takhmina")
#         page.fill("#userEmail", "test@example.com")
#         page.fill("#currentAddress", "New York")
#         page.fill("#permanentAddress", "USA")

#         # Click submit
#         page.click("#submit")

#         # Verify result
#         page.wait_for_selector("#output")
#         assert "Takhmina" in page.text_content("#output")