from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from url import Url
from locators import MainPageLocators, ProfilePageLocators, LoginPageLocators


class TestProfile():

    #3.1 переход в личный кабинет по клику на «Личный кабинет» на главной странице
    def test_enter_accaunt_button_profile_on_main_page(self, driver_login):
        driver = driver_login

        driver.find_element(*MainPageLocators.BUTTON_PROFILE).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(ProfilePageLocators.PROFILE_PAGE))

        assert driver.current_url == Url.PROFILE_PAGE

    #3.2 переход из личного кабинета в конструктор по клику на «Конструктор»
    def test_enter_builder_button_builder_from_profile(self, driver_login):
        driver = driver_login

        driver.find_element(*MainPageLocators.BUTTON_PROFILE).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(ProfilePageLocators.PROFILE_PAGE))

        driver.find_element(*ProfilePageLocators.BUTTON_BUILDER).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.MAIN_PAGE))

        assert driver.current_url == Url.MAIN_PAGE

    #3.3 переход из личного кабинета в конструктор на логотип Stellar Burgers
    def test_enter_builder_button_logotip_from_profile(self, driver_login):
        driver = driver_login

        driver.find_element(*MainPageLocators.BUTTON_PROFILE).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(ProfilePageLocators.PROFILE_PAGE))

        driver.find_element(*ProfilePageLocators.LOGOTIP_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.MAIN_PAGE))

        assert driver.current_url == Url.MAIN_PAGE

    #3.4 выход из аккаунта по кнопке «Выйти» в личном кабинете
    def test_logout_button_logout_from_profile(self, driver_login):
        driver = driver_login

        driver.find_element(*MainPageLocators.BUTTON_PROFILE).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(ProfilePageLocators.PROFILE_PAGE))

        driver.find_element(*ProfilePageLocators.BUTTON_LOGOUT).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_PAGE))

        assert driver.current_url == Url.LOGIN_PAGE
