from selenium.webdriver.common.by import By
from .base_page import BasePage


class VtbMainPage(BasePage):
    """Главная страница ВТБ"""
    
    # Локаторы
    DEPOSITS_AND_ACCOUNTS_LINK = (By.XPATH, "//a[contains(@href, '/personal/vklady-i-scheta/') and not(contains(@href, 'vtb-vklad-r'))]")
    VTB_VKLAD_R_LINK = (By.XPATH, "//a[contains(@href, '/personal/vklady-i-scheta/vtb-vklad-r/')]")
    
    # Новые локаторы
    DVOJNAYA_VYGODA_LINK = (By.XPATH, "//a[contains(@href, '/personal/vklady-i-scheta/dvojnaya-vygoda/')]")
    INVESTICII_PDS_LINK = (By.XPATH, "//a[contains(@href, '/personal/investicii/pds/')]")
    
    # Меню
    PERSONAL_MENU = (By.XPATH, "//button[contains(text(), 'Частным лицам') or contains(text(), 'Для себя')]")
    INVESTICII_MENU = (By.XPATH, "//a[contains(text(), 'Инвестиции') or contains(@href, 'investicii')]")
    INVESTICII_PDS_IN_MENU = (By.XPATH, "//a[contains(@href, '/personal/investicii/pds/')]")
    
    def open_deposits_and_accounts(self):
        """Перейти в раздел 'Вклады и счета'"""
        self.click_element(self.DEPOSITS_AND_ACCOUNTS_LINK)
        return VtbDepositsPage(self.driver, self.driver.current_url)
    
    def open_dvojnaya_vygoda(self):
        """Перейти в раздел 'Двойная выгода'"""
        self.click_element(self.DVOJNAYA_VYGODA_LINK)
        return VtbDvojnayaVygodaPage(self.driver, self.driver.current_url)
    
    def open_investicii_pds(self):
        """Перейти в раздел 'Инвестиции ПДС'"""
        self.click_element(self.INVESTICII_PDS_LINK)
        return VtbInvesticiiPDSPage(self.driver, self.driver.current_url)


class VtbDepositsPage(BasePage):
    """Страница 'Вклады и счета'"""
    
    # Локаторы
    VTB_VKLAD_R_BUTTON = (By.XPATH, "//a[contains(@href, '/personal/vklady-i-scheta/vtb-vklad-r/')]")
    DVOJNAYA_VYGODA_BUTTON = (By.XPATH, "//a[contains(@href, '/personal/vklady-i-scheta/dvojnaya-vygoda/')]")
    
    def open_vtb_vklad_r(self):
        """Перейти на страницу 'ВТБ Вклад R'"""
        self.click_element(self.VTB_VKLAD_R_BUTTON)
        return VtbVkladRPage(self.driver, self.driver.current_url)
    
    def open_dvojnaya_vygoda(self):
        """Перейти на страницу 'Двойная выгода'"""
        self.click_element(self.DVOJNAYA_VYGODA_BUTTON)
        return VtbDvojnayaVygodaPage(self.driver, self.driver.current_url)


class VtbVkladRPage(BasePage):
    """Страница 'ВТБ Вклад R'"""
    pass


class VtbDvojnayaVygodaPage(BasePage):
    """Страница 'Двойная выгода'"""
    
    # Дополнительные локаторы для страницы
    CALCULATOR_BUTTON = (By.XPATH, "//button[contains(text(), 'Рассчитать') or contains(text(), 'Калькулятор')]")
    OPEN_DEPOSIT_BUTTON = (By.XPATH, "//button[contains(text(), 'Открыть вклад')]")
    
    def click_calculator(self):
        """Нажать кнопку калькулятора"""
        self.click_element(self.CALCULATOR_BUTTON)
    
    def click_open_deposit(self):
        """Нажать кнопку 'Открыть вклад'"""
        self.click_element(self.OPEN_DEPOSIT_BUTTON)


class VtbInvesticiiPDSPage(BasePage):
    """Страница 'Инвестиции ПДС'"""
    
    # Локаторы для страницы
    LEARN_MORE_BUTTON = (By.XPATH, "//button[contains(text(), 'Узнать подробнее')]")
    OPEN_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Открыть счет')]")
    FAQ_SECTION = (By.XPATH, "//h2[contains(text(), 'Частые вопросы') or contains(text(), 'FAQ')]")
    
    def click_learn_more(self):
        """Нажать кнопку 'Узнать подробнее'"""
        self.click_element(self.LEARN_MORE_BUTTON)
    
    def click_open_account(self):
        """Нажать кнопку 'Открыть счет'"""
        self.click_element(self.OPEN_ACCOUNT_BUTTON)
    
    def scroll_to_faq(self):
        """Прокрутить к разделу FAQ"""
        element = self.wait_for_element(self.FAQ_SECTION)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)


# Не забудьте обновить импорт в test_vtb_navigation.py
# Добавьте новые классы в импорт:
# from pages.vtb_pages import VtbMainPage, VtbDepositsPage, VtbVkladRPage, VtbDvojnayaVygodaPage, VtbInvesticiiPDSPage