import allure
import datetime
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time


@pytest.fixture(scope="function")  #  фикстура по запуску браузера, скоуп функ - драйвер открывается и закр для каждого теста
def driver():
    chrome_options = Options()
    driver = webdriver.Chrome(options=chrome_options)  #  открывается браузер хром, скачать надо библ webdriver-manager
    driver.maximize_window()  #  открывает браузер на весь экран
    yield driver  #  возвращает драйвер
    attach = driver.get_screenshot_as_png()  #  добавление скриншотов
    allure.attach(attach, name=f"Screenshot {datetime.datetime(2026, 3, 19)}", attachment_type=allure.attachment_type.PNG)  #  вывод скриншота в аллюр
    driver.quit()  #  закрывает браузер (тирдаун - действия после окончания тестов)