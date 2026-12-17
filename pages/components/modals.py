import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage


class ModalsComponent(BasePage):
    """ Компонент для работы с модальными окнами: Заказать звонок, Быстрый просмотр, Задать вопрос """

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

    @allure.step('Метод наведения курсора на элемент ховера")')
    def get_hover(self, locator):
        """ Универсальный метод наведению курсора на элемент, чтобы появился ховер """
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator))
        element = self.find(locator)
        ActionChains(self.driver).move_to_element(element).perform()
        return self

    @allure.step('Метод ввод текста "{value}" в поле {locator}')
    def enter_text(self, locator, value: str) -> "ModalsComponent":
        """ Универсальный метод ввода данных в любое текстовое поле """
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        self.type(locator, value)
        return self

    @allure.step('Нажатие клавиши Enter в поле {locator}')
    def press_enter(self, locator):
        """
        Универсальный метод нажатия Enter после ввода данных.
        Нужен для триггера AJAX-валидации (промокоды, поиск и т.д.).
        """
        element = self.find(locator)
        element.send_keys(Keys.ENTER)
        return self

    @allure.step('Универсальный метод очистки поля')
    def clear_field(self, locator):
        """ Универсальный метод удаления значений из инпут-полей """
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        self.find(locator).clear()
        return self

    # ==================================================================================================================
    # === ПРОВЕРКИ ===
    # ==================================================================================================================
    @allure.step('Метод ожидания видимости элемента {locator}')
    def wait_visible_element(self, locator, timeout=10) -> bool:
        """
        Ждет, пока элемент станет видимым на странице (метод нужен для того, чтобы искать какой-то элемент перед действием (замена time.sleep))
        (ставлю его перед прогрузкой какого-то элемента на странице)
        """
        WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
        return self

    @allure.step('Метод проверки_наличия_отображения_появления элемента на странице')
    def is_visible_element(self, locator) -> bool:
        """ Универсальный метод проверки_наличия_отображения элемента на странице """
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        return self.is_visible(locator)

    @allure.step('Метод проверки, что элемента нет на странице')
    def is_invisible_element(self, locator, timeout=5):
        """ Универсальный метод проверки, что элемент НЕ виден или отсутствует в DOM """
        WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))
        return self

    @allure.step('Метод получения текста')
    def check_text(self, locator) -> str:
        """ Универсальный метод проверки текста заголовков или ошибок под полями """
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        return self.get_text(locator)

    @allure.step('Метод проверки заполнения инпут-полей ("в полях есть данные?")')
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

    @allure.step('Метод проверки наличия карточек в результирующем списке (в выпадашке)')
    def get_search_results_count(self, locator) -> int:
        """Возвращает количество найденных элементов в выпадашке"""
        #    1) Жду, когда хотя бы один элемент появится в списке (на случай долгой загрузки)
        self.find(locator)
        #    2) Возвращаю длину полученного списка
        return len(self.find_all(locator))