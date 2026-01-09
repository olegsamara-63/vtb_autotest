#Вот пример автотеста для перехода с главной страницы ВТБ на указанные страницы с использованием Python 3.14, Selenium и pytest:

## 1. Сначала установите WebDriver для браузера (например, Chrome)

```bash
# Установите ChromeDriver через pip
pip install webdriver-manager
```

## 2. Создайте структуру проекта

```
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
```

## 3. `requirements.txt`

```txt
selenium==4.15.0
pytest==7.4.3
webdriver-manager==4.0.1
pytest-html==4.1.1
```

## 4. `conftest.py` - конфигурация фикстур pytest

```python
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
```

## 5. `pages/base_page.py` - базовый класс страницы

```python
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
```

## 6. `pages/vtb_pages.py` - страницы ВТБ

```python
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
```

## 7. `tests/test_vtb_navigation.py` - тесты

```python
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
```

## 8. Альтернативная упрощенная версия (без Page Object)

```python
# test_vtb_simple.py
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


class TestVtbSimple:
    """Упрощенная версия тестов без Page Object"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Настройка драйвера"""
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 10)
        yield
        self.driver.quit()
    
    def click_and_wait(self, locator, timeout=10):
        """Кликнуть и подождать загрузки"""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
        self.wait.until(EC.url_changes(self.driver.current_url))
    
    def test_navigate_to_deposits(self):
        """Переход на страницу вкладов"""
        # Открыть главную страницу
        self.driver.get("https://www.vtb.ru")
        
        # Найти и кликнуть на ссылку "Вклады и счета"
        # Может потребоваться адаптировать локатор под актуальную структуру сайта
        deposits_link = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//a[contains(@href, '/personal/vklady-i-scheta/')]")
            )
        )
        deposits_link.click()
        
        # Проверить URL
        self.wait.until(EC.url_to_be("https://www.vtb.ru/personal/vklady-i-scheta/"))
        assert self.driver.current_url == "https://www.vtb.ru/personal/vklady-i-scheta/"
        print(f"✓ Перешли на: {self.driver.current_url}")
    
    def test_navigate_to_vtb_vklad_r(self):
        """Переход на страницу ВТБ Вклад R"""
        # Открыть главную страницу
        self.driver.get("https://www.vtb.ru")
        
        # Найти и кликнуть на ссылку "ВТБ Вклад R"
        # Может потребоваться адаптировать локатор
        vklad_r_link = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//a[contains(@href, '/personal/vklady-i-scheta/vtb-vklad-r/')]")
            )
        )
        vklad_r_link.click()
        
        # Проверить URL
        self.wait.until(EC.url_to_be("https://www.vtb.ru/personal/vklady-i-scheta/vtb-vklad-r/"))
        assert self.driver.current_url == "https://www.vtb.ru/personal/vklady-i-scheta/vtb-vklad-r/"
        print(f"✓ Перешли на: {self.driver.current_url}")


if __name__ == "__main__":
    # Запуск тестов
    import sys
    sys.exit(pytest.main(["-v", __file__]))
```

## 9. Запуск тестов

```bash
# Установите зависимости
pip install -r requirements.txt

# Запустите все тесты
pytest tests/test_vtb_navigation.py -v

# Запустите с отчетом в HTML
pytest tests/test_vtb_navigation.py -v --html=report.html

# Запустите конкретный тест
pytest tests/test_vtb_navigation.py::TestVtbNavigation::test_open_deposits_and_accounts_page -v

# Запустите упрощенную версию
python test_vtb_simple.py
```

## Примечания:

1. **Локаторы могут измениться** - структура сайта ВТБ может обновляться, поэтому локаторы нужно будет адаптировать.

2. **Ожидание элементов** - Используются явные ожидания для надежности тестов.

3. **Page Object Pattern** - Первый вариант использует паттерн Page Object для лучшей поддерживаемости кода.

4. **Проверка версий** - Убедитесь, что используете совместимые версии библиотек.

5. **Headless режим** - Для запуска в фоне можно добавить опцию `chrome_options.add_argument("--headless")`.

Тесты проверят переходы на указанные страницы и выведут результаты в консоль.
