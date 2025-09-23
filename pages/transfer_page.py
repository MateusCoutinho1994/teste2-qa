from playwright.sync_api import Page

class TransferPage:
    def __init__(self, page: Page):
        self.account_number_input = page.locator('//*[@id="__next"]/div/div[3]/form/div[1]/div[1]/input')
        self.check_digit_input = page.locator('//*[@id="__next"]/div/div[3]/form/div[1]/div[2]/input')
        self.transfer_value_input = page.locator('//*[@id="__next"]/div/div[3]/form/div[2]/input')
        self.description_input = page.locator('//*[@id="__next"]/div/div[3]/form/div[3]/input')
        self.transfer_button = page.locator('//*[@id="__next"]/div/div[3]/form/button')
        self.message_erro = page.locator('//*[@id="modalText"]')

    def transfer(self, account_number: str, check_digit: str, transfer_value: str, description: str):
        self.account_number_input.fill(account_number)
        self.check_digit_input.fill(check_digit)
        self.transfer_value_input.fill(transfer_value)
        self.description_input.fill(description)
        self.transfer_button.click()