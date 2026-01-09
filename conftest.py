import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


@pytest.fixture(scope="function")
def driver():
    """Фикстура для создания драйвера браузера"""
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-notifications")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    # Вариант 1: Явный путь к chromedriver
    service = Service('/usr/local/bin/chromedriver')
    
    # Вариант 2: Если chromedriver в PATH
    # service = Service('chromedriver')
    
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    yield driver
    
    # Закрытие браузера после теста
    driver.quit()


@pytest.fixture
def vtb_url():
    """Фикстура для базового URL ВТБ"""
    return "https://www.vtb.ru"