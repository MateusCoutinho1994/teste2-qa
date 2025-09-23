from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.email_input = page.locator('//*[@id="__next"]/div/div[2]/div/div[1]/form/div[1]/input')
        self.password_input = page.locator('//*[@id="__next"]/div/div[2]/div/div[1]/form/div[2]/div/input')
        self.login_button = page.locator('//*[@id="__next"]/div/div[2]/div/div[1]/form/div[3]/button[1]')
        self.register_button = page.locator('//*[@id="__next"]/div/div[2]/div/div[1]/form/div[3]/button[2]')
        self.register_sucess = page.locator('//*[@id="__next"]/div/div[3]/div/div[2]')
        self.error_message = page.locator('//*[@id="__next"]/div/div[3]/div/div[2]')
        self.close_button_message_sucess = page.locator('//*[@id="btnCloseModal"]')

    def navigate(self):
        self.page.goto("https://bugbank.netlify.app/")

    def login(self, email: str, password: str):
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.login_button.click()
    
    def register(self):
         self.register_button.click()
        
    def close_message(self):
        self.close_button_message_sucess.click()
