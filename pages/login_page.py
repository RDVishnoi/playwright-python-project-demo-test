class LoginPage:

    def __init__(self, page):
        self.page = page
        self.username_input = "#Admin"
        self.password_input = "#admin123"
        self.login_button = "#login"

    def open(self, url):
        self.page.goto(url)

    def login(self, Admin, admin123):
        self.page.fill(self.username_input, Admin)
        self.page.fill(self.password_input, admin123)
        self.page.click(self.login_button)

