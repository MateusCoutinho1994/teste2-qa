import pytest
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.home_page import HomePage
from pages.transfer_page import TransferPage

@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        yield page
        browser.close()

def test_login_error(page):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login("usuario@teste.com", "senha123")

    assert login_page.error_message.is_visible

def test_register_sucess(page):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.register()

    register_page = RegisterPage(page)
    register_page.register("usuario@teste.com", "Teste123", "senha123", "senha123")

    assert login_page.register_sucess.is_visible

def test_login_sucess(page):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.register()

    register_page = RegisterPage(page)
    register_page.register("usuario@teste.com", "Teste123", "senha123", "senha123")
    
    login_page.close_message()
    login_page.login("usuario@teste.com", "senha123")

    home_page = HomePage(page)
    assert home_page.home_message.is_visible

def test_transfer_error(page):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.register()

    register_page = RegisterPage(page)
    register_page.register("usuario@teste.com", "Teste123", "senha123", "senha123")
    
    login_page.close_message()
    login_page.login("usuario@teste.com", "senha123")

    home_page = HomePage(page)
    home_page.transfer()

    transfer_page = TransferPage(page)
    transfer_page.transfer("1111", "1", "1000", "Teste")
    assert transfer_page.message_erro.is_visible

    

