class DashboardPage:

    def __init__(self, page):
        self.page = page
        self.search_box = "#search"
        self.add_button = "#add"
        self.edit_button = "#edit"

    def search(self, text):
        self.page.fill(self.search_box, text)
        self.page.press(self.search_box, "Enter")

    def click_add(self):
        self.page.click(self.add_button)

    def click_edit(self):
        self.page.click(self.edit_button)

