from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from url import Url
from data import RegisteredData
from locators import MainPageLocators, RegistrationPageLocators, LoginPageLocators, ForgoutPasswordPageLocators


class TestLogin():

    #2.1 вход по кнопке «Войти в аккаунт» на главной странице
    def test_enter_button_enter_accaunt_on_main_page(self, driver):
        driver.get(Url.MAIN_PAGE)

        driver.find_element(*MainPageLocators.BUTTON_ENTER_ACCAUNT).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_PAGE))

        driver.find_element(*LoginPageLocators.FIELD_EMAIL).send_keys(RegisteredData.EMAIL)
        driver.find_element(*LoginPageLocators.FIELD_PASSWORD).send_keys(RegisteredData.PASSWORD)
        driver.find_element(*LoginPageLocators.BUTTON_LOGIN).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.MAIN_PAGE))

        assert driver.current_url == Url.MAIN_PAGE

    #2.2 вход через кнопку «Личный кабинет» на главной странице
    def test_enter_button_profile_on_main_page(self, driver):
        driver.get(Url.MAIN_PAGE)

        driver.find_element(*MainPageLocators.BUTTON_PROFILE).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_PAGE))

        driver.find_element(*LoginPageLocators.FIELD_EMAIL).send_keys(RegisteredData.EMAIL)
        driver.find_element(*LoginPageLocators.FIELD_PASSWORD).send_keys(RegisteredData.PASSWORD)
        driver.find_element(*LoginPageLocators.BUTTON_LOGIN).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.MAIN_PAGE))

        assert driver.current_url == Url.MAIN_PAGE

    #2.3 вход через кнопку в форме регистрации
    def test_enter_button_enter_accaunt_on_registr_page(self, driver):
        driver.get(Url.REGISTRATION_PAGE)

        driver.find_element(*RegistrationPageLocators.BUTTON_ENTER_ACCAUNT).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_PAGE))

        driver.find_element(*LoginPageLocators.FIELD_EMAIL).send_keys(RegisteredData.EMAIL)
        driver.find_element(*LoginPageLocators.FIELD_PASSWORD).send_keys(RegisteredData.PASSWORD)
        driver.find_element(*LoginPageLocators.BUTTON_LOGIN).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.MAIN_PAGE))

        assert driver.current_url == Url.MAIN_PAGE

    #2.4 вход через кнопку в форме восстановления пароля
    def test_enter_button_enter_accaunt_on_forgot_password_page(self, driver):
        driver.get(Url.FORGOT_PASSWORD_PAGE)

        driver.find_element(*ForgoutPasswordPageLocators.BUTTON_ENTER_ACCAUNT).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_PAGE))

        driver.find_element(*LoginPageLocators.FIELD_EMAIL).send_keys(RegisteredData.EMAIL)
        driver.find_element(*LoginPageLocators.FIELD_PASSWORD).send_keys(RegisteredData.PASSWORD)
        driver.find_element(*LoginPageLocators.BUTTON_LOGIN).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.MAIN_PAGE))

        assert driver.current_url == Url.MAIN_PAGE
