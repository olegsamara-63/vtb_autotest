Создаём и запускаем автотест для перехода с главной страницы сайта Банка ВТБ на указанные нами страницы сайта Банка ВТБ с использованием Python 3.14 и Модулей Selenium и pytest:

1. Установим WebDriver для браузера (Chrome), установка также как и Модули, в терминале:
# Установка ChromeDriver через pip
pip install webdriver-manager
2. Структура проекта выглядит так:
vtb_autotest/
├── tests/
│   ├── __init__.py
│   └── test_vtb_navigation.py
├── pages/
│   ├── __init__.py
│   ├── base_page.py
│   └── vtb_pages.py
├── conftest.py
└── requirements.txt
3. requirements.txt
у всех уже такой файл в Папке проекта Folders_Project есть, в нём есть:

selenium==4.15.0
pytest==7.4.3
webdriver-manager==4.0.1
pytest-html==4.1.1
4. Создадим файл, с раширением .py:
conftest.py -это будет конфигурация фикстур pytest

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options


@pytest.fixture(scope="function")
def driver():
    """Фикстура для создания драйвера браузера"""
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-notifications")
    
    # Инициализация драйвера с автоматической загрузкой ChromeDriver
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )
    
    yield driver
    
    # Закрытие браузера после теста
    driver.quit()


@pytest.fixture
def vtb_url():
    """Фикстура для базового URL ВТБ"""
    return "https://www.vtb.ru"
5.Создадим файл с расширением /py - pages/base_page.py - базовый класс страницы, создайте файл , скопируем содержимое и вставим:
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:
    def __init__(self, driver, url):
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        """Открыть страницу"""
        self.driver.get(self.url)
        return self

    def wait_for_element(self, locator):
        """Ожидать появления элемента"""
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            raise TimeoutException(f"Элемент {locator} не найден за отведенное время")

    def click_element(self, locator):
        """Кликнуть по элементу"""
        element = self.wait_for_element(locator)
        element.click()

    def get_current_url(self):
        """Получить текущий URL"""
        return self.driver.current_url
6. Создадим файл , который будет хранить у себя и выдавать нашему Коду адреса страниц сайта Банка ВТБ: pages/vtb_pages.py - страницы ВТБ
from selenium.webdriver.common.by import By
from .base_page import BasePage


class VtbMainPage(BasePage):
    """Главная страница ВТБ"""
    
    # Локаторы
    DEPOSITS_AND_ACCOUNTS_LINK = (By.XPATH, "//a[contains(@href, '/personal/vklady-i-scheta/') and not(contains(@href, 'vtb-vklad-r'))]")
    VTB_VKLAD_R_LINK = (By.XPATH, "//a[contains(@href, '/personal/vklady-i-scheta/vtb-vklad-r/')]")
    PERSONAL_MENU = (By.XPATH, "//button[contains(text(), 'Частным лицам') or contains(text(), 'Для себя')]")
    
    def open_deposits_and_accounts(self):
        """Перейти в раздел 'Вклады и счета'"""
        self.click_element(self.DEPOSITS_AND_ACCOUNTS_LINK)
        return VtbDepositsPage(self.driver, self.driver.current_url)


class VtbDepositsPage(BasePage):
    """Страница 'Вклады и счета'"""
    
    # Локаторы
    VTB_VKLAD_R_BUTTON = (By.XPATH, "//a[contains(@href, '/personal/vklady-i-scheta/vtb-vklad-r/')]")
    
    def open_vtb_vklad_r(self):
        """Перейти на страницу 'ВТБ Вклад R'"""
        self.click_element(self.VTB_VKLAD_R_BUTTON)
        return VtbVkladRPage(self.driver, self.driver.current_url)


class VtbVkladRPage(BasePage):
    """Страница 'ВТБ Вклад R'"""
    pass
7. Создадим файл Автотестирования: tests/test_vtb_navigation.py - тесты
import pytest
from pages.vtb_pages import VtbMainPage, VtbDepositsPage, VtbVkladRPage


class TestVtbNavigation:
    """Тесты навигации по сайту ВТБ"""
    
    @pytest.fixture(autouse=True)
    def setup(self, driver, vtb_url):
        """Настройка перед каждым тестом"""
        self.driver = driver
        self.vtb_url = vtb_url
        self.main_page = VtbMainPage(driver, vtb_url)
    
    def test_open_deposits_and_accounts_page(self):
        """Тест перехода на страницу 'Вклады и счета'"""
        # Открыть главную страницу
        self.main_page.open()
        
        # Перейти на страницу "Вклады и счета"
        deposits_page = self.main_page.open_deposits_and_accounts()
        
        # Проверить URL
        current_url = deposits_page.get_current_url()
        expected_url = "https://www.vtb.ru/personal/vklady-i-scheta/"
        
        assert current_url == expected_url, \
            f"Ожидался URL: {expected_url}, получен: {current_url}"
        
        print(f"✓ Успешно перешли на страницу: {current_url}")
    
    def test_open_vtb_vklad_r_page_from_main(self):
        """Тест перехода на страницу 'ВТБ Вклад R' с главной страницы"""
        # Открыть главную страницу
        self.main_page.open()
        
        # Перейти на страницу "ВТБ Вклад R"
        self.main_page.click_element(self.main_page.VTB_VKLAD_R_LINK)
        vklad_r_page = VtbVkladRPage(self.driver, self.driver.current_url)
        
        # Проверить URL
        current_url = vklad_r_page.get_current_url()
        expected_url = "https://www.vtb.ru/personal/vklady-i-scheta/vtb-vklad-r/"
        
        assert current_url == expected_url, \
            f"Ожидался URL: {expected_url}, получен: {current_url}"
        
        print(f"✓ Успешно перешли на страницу: {current_url}")
    
    def test_navigation_chain(self):
        """Тест цепочки переходов: Главная → Вклады и счета → ВТБ Вклад R"""
        # 1. Открыть главную страницу
        self.main_page.open()
        
        # 2. Перейти на страницу "Вклады и счета"
        deposits_page = self.main_page.open_deposits_and_accounts()
        deposits_url = deposits_page.get_current_url()
        assert deposits_url == "https://www.vtb.ru/personal/vklady-i-scheta/", \
            "Не удалось перейти на страницу 'Вклады и счета'"
        
        # 3. Перейти на страницу "ВТБ Вклад R"
        vklad_r_page = deposits_page.open_vtb_vklad_r()
        vklad_r_url = vklad_r_page.get_current_url()
        
        expected_vklad_r_url = "https://www.vtb.ru/personal/vklady-i-scheta/vtb-vklad-r/"
        assert vklad_r_url == expected_vklad_r_url, \
            "Не удалось перейти на страницу 'ВТБ Вклад R'"
        
        print(f"✓ Успешно прошли цепочку переходов:")
        print(f"  Главная → {deposits_url} → {vklad_r_url}")


if __name__ == "__main__":
    pytest.main(["-v", "-s"])
8. Запускаем тесты:
# Установленные зависимости уже есть, мы устанавливали все зависимости в Задании №5
pip install -r requirements.txt

# Запускаем все тесты
pytest tests/test_vtb_navigation.py -v

# Запускаем с созданием отчетов, которые нам выдаст наш Код в удобном формате - в формате  HTML:
pytest tests/test_vtb_navigation.py -v --html=report.html

# Запустим конкретный тест, если вдруг есть какие то сомнения:
pytest tests/test_vtb_navigation.py::TestVtbNavigation::test_open_deposits_and_accounts_page -v

# Запустите упрощенную версию
python test_vtb_simple.py