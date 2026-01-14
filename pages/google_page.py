class GooglePage:
    def __init__(self, page):
        self.page = page
        self.search_box = "[name='q']"

    def open(self):
        self.page.goto("https://www.google.com/ncr")

    def search(self, text):
        self.page.fill(self.search_box, text)
        self.page.press(self.search_box, "Enter")

    def first_result_text(self):
        self.page.wait_for_selector("h3")
        return self.page.text_content("h3")
