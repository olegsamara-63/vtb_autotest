from selenium.webdriver.common.by import By
from .base_page import BasePage


class VtbMainPage(BasePage):
    """Главная страница ВТБ"""
    
    # Локаторы
    #DEPOSITS_AND_ACCOUNTS_LINK = (By.XPATH, "//a[contains(@href, '/personal/vklady-i-scheta/') and not(contains(@href, 'vtb-vklad-r'))]")
    #VTB_VKLAD_R_LINK = (By.XPATH, "//a[contains(@href, '/personal/vklady-i-scheta/vtb-vklad-r/')]")
    #PERSONAL_MENU = (By.XPATH, "//button[contains(text(), 'Частным лицам') or contains(text(), 'Для себя')]")
    
    # Альтернативные локаторы (попробуйте разные варианты):
    
    # Вариант 1: Более простой локатор
    DEPOSITS_AND_ACCOUNTS_LINK = (By.XPATH, "//a[contains(@href, '/personal/vklady-i-scheta')]")
    
    # Вариант 2: По тексту ссылки
    DEPOSITS_AND_ACCOUNTS_LINK = (By.LINK_TEXT, "Вклады и счета")
    
    # Вариант 3: По CSS селектору
    DEPOSITS_AND_ACCOUNTS_LINK = (By.CSS_SELECTOR, "a[href*='vklady-i-scheta']")
    
    # Вариант 4: По частичному тексту
    DEPOSITS_AND_ACCOUNTS_LINK = (By.XPATH, "//a[contains(text(), 'Вклады')]")
    
    VTB_VKLAD_R_LINK = (By.XPATH, "//a[contains(@href, 'vtb-vklad-r')]")
    
    # Меню может быть не кнопкой, а ссылкой
    PERSONAL_MENU = (By.XPATH, "//a[contains(text(), 'Частным лицам') or contains(text(), 'Для себя')]")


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