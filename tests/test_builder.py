import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators


class TestBuilder():

    buttons_and_sections = [[MainPageLocators.TOPPINGS_BUTTON, MainPageLocators.TOPPINGS_SECTION],
                            [MainPageLocators.SAUCES_BUTTON, MainPageLocators.SAUCES_SECTION],
                            [MainPageLocators.BUNS_BUTTON, MainPageLocators.BUNS_SECTION]]

    #4.0 работают переходы по разделам «Начинки», «Соусы», «Булки»
    @pytest.mark.parametrize('button, section', buttons_and_sections)
    def test_transition_builder_sections(self, driver_main_page, button, section):
        driver = driver_main_page

        driver.find_element(*button).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(section))

        visibility_section = driver.find_element(*section)

        assert visibility_section.is_displayed()
