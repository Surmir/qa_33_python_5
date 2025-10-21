from selenium.webdriver.common.by import By

#локаторы для главной страницы
class MainPageLocators():
    #заголовок главной страницы
    MAIN_PAGE = (By.XPATH, ".//h1[text()='Соберите бургер']")
    #кнопка'Войти в аккаунт'
    BUTTON_ENTER_ACCAUNT = (By.XPATH, ".//button[text()='Войти в аккаунт']")
    #кнопка'Личный Кабинет'
    BUTTON_PROFILE = (By.XPATH, ".//p[text()='Личный Кабинет']")
    #переходы по секции конструктора
    BUNS_BUTTON = (By.XPATH, ".//span[text()='Булки']")
    SAUCES_BUTTON = (By.XPATH, ".//span[text()='Соусы']")
    TOPPINGS_BUTTON = (By.XPATH, ".//span[text()='Начинки']")
    #секции конструктора
    BUNS_SECTION = (By.XPATH, ".//h2[text()='Булки']")
    SAUCES_SECTION = (By.XPATH, ".//h2[text()='Соусы']")
    TOPPINGS_SECTION = (By.XPATH, ".//h2[text()='Начинки']")

#локаторы для страницы регистрации
class RegistrationPageLocators():
    #заголовок страницы регистрации
    REGISTR_PAGE = (By.XPATH, ".//h2[text()='Регистрация']")
    #поле имя
    FIELD_NAME = (By.XPATH, "(.//input[@name='name'])[1]")
    #поле email
    FIELD_EMAIL = (By.XPATH, "(.//input[@name='name'])[2]")
    #поле пароль
    FIELD_PASSWORD = (By.XPATH, ".//input[@name='Пароль']")
    #кнопка'Зарегистрироваться'
    BUTTON_REGISTR = (By.XPATH, ".//button[text()='Зарегистрироваться']")
    #сообщение об ошибке'Некорректный пароль'
    ERROR_PASSWORD_MESSAGE = (By.XPATH, ".//P[text()='Некорректный пароль']")
    #кнопка'Войти'
    BUTTON_ENTER_ACCAUNT = (By.XPATH, ".//a[text()='Войти']")

#локаторы для страницы авторизации
class LoginPageLocators():
    #заголовок страницы авторизации
    LOGIN_PAGE = (By.XPATH, ".//h2[text()='Вход']")
    #поле email
    FIELD_EMAIL = (By.XPATH, ".//input[@name='name']")
    #поле пароль
    FIELD_PASSWORD = (By.XPATH, ".//input[@name='Пароль']")
    #кнопка'Войти'
    BUTTON_LOGIN = (By.XPATH, ".//button[text()='Войти']")

#локаторы для страницы восстановлеения пароля
class ForgoutPasswordPageLocators():
    #заголовок страницы восстановления пароля
    LOGIN_PAGE = (By.XPATH, ".//h2[text()='Восстановление пароля']")
    #кнопка'Войти'
    BUTTON_ENTER_ACCAUNT = (By.XPATH, ".//a[text()='Войти']")

#локаторы для страницы личного кабинета
class ProfilePageLocators():
    #заголовок страницы личного кабинета
    PROFILE_PAGE = (By.XPATH, ".//a[text()='Профиль']")
    #кнопка'Выход'
    BUTTON_LOGOUT = (By.XPATH, ".//button[text()='Выход']")
    #логотип'Stellar Burgers'
    LOGOTIP_BUTTON = (By.XPATH, ".//div[@class='AppHeader_header__logo__2D0X2']")
    #кнопка'Конструктор'
    BUTTON_BUILDER = (By.XPATH, ".//p[text()='Конструктор']")
