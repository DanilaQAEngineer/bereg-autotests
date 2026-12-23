import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class ProductPage(BasePage):
    """ Методы для страницы карточки товара """

    # ==================================================================================================================
    # === ДЕЙСТВИЯ ===
    # ==================================================================================================================
    @allure.step('Метод клика по элементу {locator} (через JS)')
    def click_element(self, locator):
        """ Универсальный метод клика по элементу через JS (чтобы игнорировать перекрытия (попапы, баннеры)) """
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator))
        element = self.find(locator)
        self.driver.execute_script("arguments[0].click();",
                                   element)  # Клик через JS, чтобы игнорировать перекрытия (попапы, баннеры)
        return self

    @allure.step('Метод ввод текста "{value}" в поле {locator}')
    def enter_text(self, locator, value: str) -> "ProductPage":
        """ Универсальный метод ввода данных в любое текстовое поле """
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        self.type(locator, value)
        return self

    @allure.step('Метод очистки поля')
    def clear_field(self, locator):
        """ Универсальный метод удаления значений из инпут-полей """
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        self.find(locator).clear()
        return self

    @allure.step('Метод сбора статусов заказов со страницы')
    def get_all_order_statuses(self, status_locator) -> list[str]:
        """ Универсальный метод сбора статусов заказов на странице """
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(status_locator))
        return [el.text.strip() for el in self.driver.find_elements(*status_locator)]

    @allure.step('Метод сбора названий карточек заказов со страницы')
    def get_all_titles(self, title_locator) -> list[str]:
        """ Универсальный метод сбора названий карточек заказов на странице """
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(title_locator))
        return [el.text.strip() for el in self.driver.find_elements(*title_locator)]

    # ==================================================================================================================
    # === ПРОВЕРКИ ===
    # ==================================================================================================================
    @allure.step('Метод ожидания видимости элемента {locator} на странице')
    def wait_visible_element(self, locator, timeout=10) -> bool:
        """
        Ждём, когда элемент станет видимым на странице (нужен для того, чтобы искать какой-то элемент перед действием (замена time.sleep))
        (ставлю его перед прогрузкой какого-то элемента на странице -- полная загрузка страницы)
        """
        WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
        return self

    @allure.step('Метод проверки/наличия/отображения элемента на странице')
    def is_visible_element(self, locator) -> bool:
        """ Универсальный метод проверки/наличия/отображения элемента на странице """
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        return self.is_visible(locator)

    @allure.step('Метод проверки, что элемента нет на странице')
    def is_invisible_element(self, locator, timeout=5):
        """ Универсальный метод проверки, что элемент НЕ виден или отсутствует в DOM """
        WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))
        return self

    @allure.step('Метод получения текста')
    def check_text(self, locator) -> str:
        """ Универсальный метод проверки текста заголовков/содержания или ошибок под полями """
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        return self.get_text(locator)

    @allure.step('Метод получения содержимого инпутов')
    def get_element_value(self, locator, attribute: str = 'value') -> str:
        """ Универсальный метод проверки содержания полей """
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        element = self.find(locator)
        return element.get_attribute(attribute)

    @allure.step('Метод проверки заполнения инпут-полей: "в полях есть данные?"')
    def is_field_filled(self, locator) -> bool:
        """ Универсальная проверка любого input-поля на наличие в нём значения """
        element = self.find(locator)
        value = element.get_attribute('value')
        return bool(value and value.strip())

    @allure.step('Метод проверки состояния чекбокса: "флажок в чекбоксе появился?"')
    def is_checkbox_checked(self, locator) -> bool:
        """ Универсальная проверка любого чекбокса, что он отмечен """
        element = self.driver.find_element(*locator)
        return element.is_selected()