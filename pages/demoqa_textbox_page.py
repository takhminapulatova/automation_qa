class DemoQATextBoxPage:
    def __init__(self, page):
        self.page = page

        # Locators
        self.name = "#userName"
        self.email = "#userEmail"
        self.current_address = "#currentAddress"
        self.permanent_address = "#permanentAddress"
        self.submit_button = "#submit"
        self.output = "#output"

    def open(self):
        self.page.goto("https://demoqa.com/text-box")

    def fill_form(self, name, email, current_addr, permanent_addr):
        self.page.fill(self.name, name)
        self.page.fill(self.email, email)
        self.page.fill(self.current_address, current_addr)
        self.page.fill(self.permanent_address, permanent_addr)

    def submit(self):
        self.page.click(self.submit_button)

    def get_output_text(self):
        self.page.wait_for_selector(self.output)
        return self.page.text_content(self.output)