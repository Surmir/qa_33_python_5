from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators


class TestBuilder():

    #4.1 работает переход к разделу «Начинки»
    def test_transition_from_buns_to_topping(self, driver_main_page):
        driver = driver_main_page

        driver.find_element(*MainPageLocators.TOPPINGS_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.TOPPINGS_SECTION))

        topping_section = driver.find_element(*MainPageLocators.TOPPINGS_SECTION)

        assert topping_section.is_displayed()

    #4.2 работает переход к разделу «Соусы»
    def test_transition_from_topping_to_sauces(self, driver_main_page):
        driver = driver_main_page

        driver.find_element(*MainPageLocators.TOPPINGS_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.TOPPINGS_SECTION))

        driver.find_element(*MainPageLocators.SAUCES_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.SAUCES_SECTION))

        sauces_section = driver.find_element(*MainPageLocators.SAUCES_SECTION)

        assert sauces_section.is_displayed()

    #4.3 работает переход к разделу «Булки»
    def test_transition_from_sauces_to_buns(self, driver_main_page):
        driver = driver_main_page

        driver.find_element(*MainPageLocators.SAUCES_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.SAUCES_SECTION))

        driver.find_element(*MainPageLocators.BUNS_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.BUNS_SECTION))

        buns_section = driver.find_element(*MainPageLocators.BUNS_SECTION)

        assert buns_section.is_displayed()
