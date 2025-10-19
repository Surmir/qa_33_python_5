import random

#зарегистрированный пользователь
class RegisteredData():
    NAME = 'Vasilii'
    EMAIL = 'vasiliikasatov33100@yandex.ru'
    PASSWORD = '100fer'   

#рандомные данные для регистрации пользователя
class RandomData():
    NAME = f"Vasilii{random.randint(100, 999)}"
    EMAIL = f"vasiliikasatov33{random.randint(101, 999)}@yandex.ru"
    PASSWORD = random.randint(100000, 999999)
    #некорректный пароль
    ERROR_PASSWORD = random.randint(10000, 99999)
