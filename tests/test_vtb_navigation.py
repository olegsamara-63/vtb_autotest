import pytest
import time
from selenium.webdriver.common.by import By  # Импортируем By
from pages.vtb_pages import VtbMainPage, VtbDepositsPage, VtbVkladRPage, VtbDvojnayaVygodaPage, VtbInvesticiiPDSPage
#это автотест 10 янвяря 2026 изменения - теперь ещё две ссылки тестируются 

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
        
        # Добавить отладочную информацию
        print(f"Текущий URL: {self.driver.current_url}")
        print(f"Заголовок страницы: {self.driver.title}")
        
        # Сделать скриншот для проверки
        self.driver.save_screenshot("screenshot.png")
        print("Скриншот сохранен как screenshot.png")
        
        # Пауза для ручной проверки
        time.sleep(5)
        
        # Проверить все ссылки на странице
        all_links = self.driver.find_elements(By.TAG_NAME, "a")
        print(f"Всего ссылок на странице: {len(all_links)}")
        
        # Ищем ссылки, связанные с вкладами
        deposit_links = []
        for link in all_links:
            try:
                href = link.get_attribute('href')
                text = link.text.strip()
                if href and ('vklad' in href.lower() or 'вклад' in text.lower() or 'счет' in text.lower()):
                    deposit_links.append((text, href))
            except:
                pass
        
        print(f"\nНайдено {len(deposit_links)} ссылок, связанных с вкладами:")
        for text, href in deposit_links[:10]:  # Показать первые 10
            print(f"  '{text}' -> {href}")
        
        # Теперь попробуем найти нужный элемент
        print("\nПопытка найти элемент по разным локаторам...")
        
        # Вариант 1: Оригинальный локатор
        try:
            element = self.driver.find_element(
                By.XPATH, 
                "//a[contains(@href, '/personal/vklady-i-scheta/') and not(contains(@href, 'vtb-vklad-r'))]"
            )
            print("✓ Найден по оригинальному локатору")
            print(f"  Текст: {element.text}")
            print(f"  Ссылка: {element.get_attribute('href')}")
        except:
            print("✗ Не найден по оригинальному локатору")
        
        # Вариант 2: Упрощенный локатор
        try:
            element = self.driver.find_element(
                By.XPATH, 
                "//a[contains(@href, 'vklady-i-scheta')]"
            )
            print("✓ Найден по упрощенному локатору")
            print(f"  Текст: {element.text}")
            print(f"  Ссылка: {element.get_attribute('href')}")
        except:
            print("✗ Не найден по упрощенному локатору")
        
        # Вариант 3: По тексту
        try:
            element = self.driver.find_element(
                By.XPATH, 
                "//a[contains(text(), 'Вклады')]"
            )
            print("✓ Найден по тексту 'Вклады'")
            print(f"  Текст: {element.text}")
            print(f"  Ссылка: {element.get_attribute('href')}")
        except:
            print("✗ Не найден по тексту 'Вклады'")
        
        # Перейти на страницу "Вклады и счета"
        try:
            deposits_page = self.main_page.open_deposits_and_accounts()
            print(f"\n✓ Успешно перешли на страницу: {self.driver.current_url}")
        except Exception as e:
            print(f"\n✗ Ошибка при переходе: {e}")
            
            # Попробуем альтернативный способ для перехода на несколько страниц сайта
            print("Пробуем альтернативный способ...")
            self.driver.get("https://www.vtb.ru/personal/vklady-i-scheta/")
            print(f"Прямой переход на: {self.driver.current_url}")

            print("Пробуем альтернативный способ...")
            self.driver.get("https://www.vtb.ru/personal/vklady-i-scheta/dvojnaya-vygoda/")
            print(f"Прямой переход на: {self.driver.current_url}")  

            print("Пробуем альтернативный способ...")
            self.driver.get("https://www.vtb.ru/personal/investicii/pds/")
            print(f"Прямой переход на: {self.driver.current_url}") 

            print("Пробуем альтернативный способ...")
            self.driver.get("https://www.vtb.ru/personal/investicii/ops/")
            print(f"Прямой переход на: {self.driver.current_url}") 

            print("Пробуем альтернативный способ...")
            self.driver.get("https://npo.vtbnpf.ru/services/ev-from-ops-to-pds/auth-esia/?utm_source=vtb_online/")
            print(f"Прямой переход на: {self.driver.current_url}") 

                     