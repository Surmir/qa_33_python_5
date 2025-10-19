import pytest
from selenium import webdriver
from url import Url
from data import RegisteredData
from locators import LoginPageLocators


@pytest.fixture(scope='function')
def driver():
    driver = webdriver.Chrome()

    yield driver

    driver.quit()

@pytest.fixture(scope='function')
def driver_with_login(driver):
    driver.get(Url.LOGIN_PAGE)

    driver.find_element(*LoginPageLocators.FIELD_EMAIL).send_keys(RegisteredData.EMAIL)
    driver.find_element(*LoginPageLocators.FIELD_PASSWORD).send_keys(RegisteredData.PASSWORD)
    driver.find_element(*LoginPageLocators.BUTTON_LOGIN).click()
