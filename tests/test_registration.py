from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from url import Url
from data import RandomData
from locators import RegistrationPageLocators, LoginPageLocators


class TestRegistration():

    #1.1 успешная регистрация
    def test_success_registr(self, driver):
        driver.get(Url.REGISTRATION_PAGE)

        driver.find_element(*RegistrationPageLocators.FIELD_NAME).send_keys(RandomData.NAME)
        driver.find_element(*RegistrationPageLocators.FIELD_EMAIL).send_keys(RandomData.EMAIL)
        driver.find_element(*RegistrationPageLocators.FIELD_PASSWORD).send_keys(RandomData.PASSWORD)
        driver.find_element(*RegistrationPageLocators.BUTTON_REGISTR).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_PAGE))

        assert driver.current_url == Url.LOGIN_PAGE

    #1.2 появление ошибки при некорректном пароле
    def test_error_password(self, driver):
        driver.get(Url.REGISTRATION_PAGE)

        driver.find_element(*RegistrationPageLocators.FIELD_NAME).send_keys(RandomData.NAME)
        driver.find_element(*RegistrationPageLocators.FIELD_EMAIL).send_keys(RandomData.EMAIL)
        driver.find_element(*RegistrationPageLocators.FIELD_PASSWORD).send_keys(RandomData.ERROR_PASSWORD)
        driver.find_element(*RegistrationPageLocators.BUTTON_REGISTR).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegistrationPageLocators.ERROR_PASSWORD_MESSAGE))

        error_message = driver.find_element(*RegistrationPageLocators.ERROR_PASSWORD_MESSAGE)

        assert error_message.is_displayed()
