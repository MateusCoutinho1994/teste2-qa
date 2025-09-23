from playwright.sync_api import Page

class HomePage:
    def __init__(self, page: Page):
        self.home_message = page.locator('//*[@id="__next"]/div/div[2]/div/div[2]/p[2]')
        self.transfer_button = page.locator('//*[@id="btn-TRANSFERÊNCIA"]/span/img')

    def transfer(self):
        self.transfer_button.click()