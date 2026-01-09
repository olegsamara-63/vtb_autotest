from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:
    def __init__(self, driver, url):
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(driver, 30)

   #def open(self):
       #"""Открыть страницу"""
       #self.driver.get(self.url)
       #return self
    
    def open(self):
        """Открыть страницу"""
        self.driver.get(self.url)
        # Ждем полной загрузки страницы
        WebDriverWait(self.driver, 20).until(
            lambda driver: driver.execute_script('return document.readyState') == 'complete'
        )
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

    def find_element_with_retry(self, locator, timeout=20, poll_frequency=0.5):
        """Поиск элемента с повторными попытками"""
        wait = WebDriverWait(self.driver, timeout, poll_frequency=poll_frequency)
        return wait.until(EC.presence_of_element_located(locator))        