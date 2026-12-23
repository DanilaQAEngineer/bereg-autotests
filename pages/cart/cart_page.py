import allure
import re

from selenium.webdriver.common.keys import Keys
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class BasketPage(BasePage):
    """ Методы для тестирования корзины товаров """

    # ==================================================================================================================
    # === ДЕЙСТВИЯ ===
    # ==================================================================================================================
    @allure.step('Метод клика по элементу {locator} (через JS)')
    def click_element(self, locator):
        """ Универсальный метод клика по элементу через JS (чтобы игнорировать перекрытия (попапы, баннеры)) """
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator))
        element = self.find(locator)
        self.driver.execute_script("arguments[0].click();", element)  # Клик через JS, чтобы игнорировать перекрытия (попапы, баннеры)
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

    @allure.step('Метод ввод текста "{value}" в поле {locator}')
    def enter_text(self, locator, value: str) -> "Basket":
        """ Универсальный метод ввода данных в любое текстовое поле """
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        self.type(locator, value)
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
    def wait_visible_element(self, locator, timeout=10):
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

    @allure.step('Получение количества товаров')
    def get_count(self, locator) -> int:
        """Возвращает целое число из элемента."""
        def _get_int_value(driver):
            try:
                element = driver.find_element(*locator)
                text = element.text.strip()

                # Если текст пустой, пробуем взять из value (для input) или data-атрибутов
                if not text:
                    text = element.get_attribute('value') or element.get_attribute('data-count') or '0'

                # Очищаем от всего кроме цифр (убираем пробелы, валюту, буквы)
                clean_text = re.sub(r'[^\d]', '', text)

                return int(clean_text) if clean_text else 0
            except Exception:
                return 0

        # Ждем, пока функция вернет число больше 0 (или просто стабильное число)
        WebDriverWait(self.driver, 10).until(lambda d: _get_int_value(d) > 0)
        return _get_int_value(self.driver)
