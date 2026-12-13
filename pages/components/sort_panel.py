import re
import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage

from locators.catalog.listing_locators import LocatorsForListing


class SortPanelComponent(BasePage):
    """Компонент сортировки (универсальный, для всех страниц, где она есть)"""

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
    def enter_text(self, locator, value: str) -> "SortPanelComponent":
        """ Универсальный метод ввода данных в любое текстовое поле """
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        self.type(locator, value)
        return self

    @allure.step('Метод раскрытия выпадающего меню_списка (ховер)')
    def open_hover(self, locator):
        # Selenium не имеет встроенного hover, поэтому для наведения курсора на элемент (чтоб появилась выпадашка) используем ActionChains
        element = self.find(locator)
        ActionChains(self.driver).move_to_element(element).perform()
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

    @allure.step('Метод подсчёта количества элементов на странице')
    def get_count_elements(self, locator) -> int:
        """ Возвращает точное количество видимых карточек товаров """
        cards = self.driver.find_elements(*locator)
        return len(cards)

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

    @allure.step('Метод получение списка цен со страницы в виде float')
    def get_all_prices_as_floats(self) -> list[float]:
        """
        Метод собирает цены всех видимых карточек товаров и возвращает их как список float.
        Очищает текст от валюты, пробелов и других символов.
        """
        price_elements = self.driver.find_elements(*LocatorsForListing.PRICE_IN_CARD_SEARCH_PAGE_WITH_RESULTS)  # Находим все элементы с ценами на странице

        prices = []
        for element in price_elements:
            raw_text = element.text.strip()
            clean_text = re.sub(r'[^\d.]', '', raw_text)  # Оставляем только цифры и точку (для копеек)

            if clean_text:
                try:
                    prices.append(float(clean_text))
                except ValueError:
                    continue  # Если не удалось превратить в число — пропускаем элемент

        return prices

    @allure.step('Метод получения списка названий товаров со страницы')
    def get_all_product_titles(self) -> list[str]:
        """
        Собирает названия всех видимых карточек товаров и возвращает их как список строк.
        Очищает текст от лишних пробелов и переносов строк.
        """
        title_elements = self.driver.find_elements(*LocatorsForListing.TITLE_IN_CARD_SEARCH_PAGE_WITH_RESULTS)

        titles = []
        for element in title_elements:
            raw_text = element.text.strip()
            clean_text = re.sub(r'\s+', ' ', raw_text)  # Убираем множественные пробелы и переносы строк

            if clean_text:
                titles.append(clean_text)

        return titles
