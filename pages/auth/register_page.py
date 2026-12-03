import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


from pages.base_page import BasePage


class RegisterPage(BasePage):
    """ Методы для страницы регистрации: Главная–Авторизация–Регистрация """

    # ==================================================================================================================
    # === НАВИГАЦИЯ ===
    # ==================================================================================================================
    @allure.step('Универсальный метод очистки поля')
    def clear_field(self, locator):
        """ Универсальный метод удаления значений из полей """
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        self.find(locator).clear()
        return self

    # @allure.step('Универсальный метод клика')
    # def click_element(self, locator):
    #     """ Универсальный метод лика по чему-либо на странице """
    #     WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
    #     self.find(locator).click()
    #     return self
    @allure.step('Универсальный метод клика (JS)')
    def click_element(self, locator):
        """Универсальный метод клика. Используем JS-клик, чтобы обойти перекрытия (оверлеи)"""
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(locator))
        element = self.find(locator)
        self.driver.execute_script("arguments[0].click();", element)
        return self

    @allure.step('Ввод текста "{value}" в поле {locator}')
    def enter_text(self, locator, value: str) -> "RegisterPage":
        """ Универсальный метод ввода данных в любое текстовое поле """
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        self.type(locator, value)
        return self

    # ==================================================================================================================
    # === ПРОВЕРКИ ===
    # ==================================================================================================================
    @allure.step('Метод ожидания видимости элемента {locator}')
    def wait_visible_element(self, locator, timeout=10):
        """
        Ждет, пока элемент станет видимым на странице (метод нужен для того, чтобы искать какой-то элемент перед действием (замена time.sleep))
        (ставлю его перед прогрузкой какого-то элемента на странице)
        """
        WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
        return self

    @allure.step('Универсальный метод получения текста')
    def check_text(self, locator):
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        return self.get_text(locator)

    @allure.step('Универсальный метод проверки_наличия_отображения элемента на странице')
    def is_visible_element(self, locator) -> bool:
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        return self.is_visible(locator)

    @allure.step('Универсальный метод проверки наличия значения в инпут-полях (в полях есть данные?)')
    def is_field_filled(self, locator) -> bool:
        """ Универсальная проверка любого input-поля на наличие значения """
        element = self.find(locator)
        value = element.get_attribute('value')
        return bool(value and value.strip())

    @allure.step('Универсальная проверка состояния Универсальная проверка чекбокса (флажок в чекбоксе выставлен?)')
    def is_checkbox_checked(self, locator) -> bool:
        """ Универсальная проверка любого чекбокса, что он отмечен """
        # Ищем элемент напрямую, без ожидания видимости (чекбоксы часто скрыты)
        element = self.driver.find_element(*locator)
        return element.is_selected()

    @allure.step('Метод проверки_получения_отображения ошибки под полями')
    def check_errors(self, locator) -> str:
        """ Универсальная проверка ошибок под полями """
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        return self.get_text(locator)
