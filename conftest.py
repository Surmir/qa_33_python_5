import pytest
from selenium import webdriver
from url import Url
from data import RegisteredData
from locators import LoginPageLocators

#запуск браузера
@pytest.fixture
def driver():
    driver = webdriver.Chrome()

    yield driver

    driver.quit()

#запуск браузера с авторизацией
@pytest.fixture
def driver_login(driver):
    driver.get(Url.LOGIN_PAGE)

    driver.find_element(*LoginPageLocators.FIELD_EMAIL).send_keys(RegisteredData.EMAIL)
    driver.find_element(*LoginPageLocators.FIELD_PASSWORD).send_keys(RegisteredData.PASSWORD)
    driver.find_element(*LoginPageLocators.BUTTON_LOGIN).click()

    return driver

#запуск браузера с переходом на главную страницу сайта(для множества тестов без закрытия страницы)
@pytest.fixture(scope='class')
def driver_main_page():
    driver = webdriver.Chrome()
    driver.get(Url.MAIN_PAGE)

    yield driver

    driver.quit()
