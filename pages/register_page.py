from playwright.sync_api import Page

class RegisterPage:
    def __init__(self, page: Page):
        self.page = page
        self.email_input = page.locator('//*[@id="__next"]/div/div[2]/div/div[2]/form/div[2]/input')
        self.name_input = page.locator('//*[@id="__next"]/div/div[2]/div/div[2]/form/div[3]/input')
        self.password_input = page.locator('//*[@id="__next"]/div/div[2]/div/div[2]/form/div[4]/div/input')
        self.confirm_password_input = page.locator('//*[@id="__next"]/div/div[2]/div/div[2]/form/div[5]/div/input')
        self.register_button = page.locator('//*[@id="__next"]/div/div[2]/div/div[2]/form/button')
        # self.balance_label = page.locator('p#textBalance span')

    def register(self, email: str, name: str, password: str, confirm: str):
        self.email_input.fill(email)
        self.name_input.fill(name)
        self.password_input.fill(password)
        self.confirm_password_input.fill(confirm)
        self.register_button.click()

    def get_error_message(self) -> str:
            """Usuário ou senha inválido."""
            return self.error_message.inner_text()