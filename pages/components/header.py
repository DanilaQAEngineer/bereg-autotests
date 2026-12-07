import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains

from pages.base_page import BasePage
from pages.components.mini_widget import MiniWidgetComponent
from locators.components.header_locators import LocatorsForHeader
from locators.components.widgets_locators import LocatorsForWidgets


class HeaderComponents(BasePage):
    """Компонент шапки сайта. Доступен на любой странице."""
    def __init__(self, driver):
        # 1. ОБЯЗАТЕЛЬНО вызываем конструктор родителя (BasePage), чтобы появился self.driver
        super().__init__(driver)
        #    Инициализирую виджеты, передавая им действительные локаторы:
        #        Локаторы виджета "В сравнение":
        self.compare_widget = MiniWidgetComponent(
            driver,
            count=LocatorsForWidgets.COUNT_ICON_IN_COMPARE,    # 1. count (иконка с количеством товаров)
            widget=LocatorsForWidgets.ICON_WIDGET_COMPARE,    # 2. widget (сама иконка раздела "В сравнение" в хедере)
            dropdown=LocatorsForWidgets.DROPDOWN_MINICOMPARE,    # 3. dropdown (выпадающий список после наведения курсора на виджет)
            first_card=LocatorsForWidgets.FIRST_CARD_IN_DROPDOWN_COMPARE,    # 4. first_card (первая карточка товара в выпадающем списке)
            title_first_card=LocatorsForWidgets.TITLE_FIRST_CARD_IN_COMPARE,    # 5. title_card (название товара)
            btn_in_widget=LocatorsForWidgets.BTN_IN_COMPARE,    # 6. btn_in_widget (кнопка "В сравнение" в выпадающем списке)
            remove_btn=LocatorsForWidgets.BTN_REMOVE_FIRST_CARD_IN_COMPARE    # 7. remove_btn (кнопка "Удалить" первый товар в выпадающем списке)
        )
        #        Локаторы виджета "В избранное":
        self.favorite_widget = MiniWidgetComponent(
            driver,
            count=LocatorsForWidgets.ICON_COUNT_IN_FAVORITE,
            widget=LocatorsForWidgets.ICON_WIDGET_FAVORITE,
            dropdown=LocatorsForWidgets.DROPDOWN_MINIFAVORITE,
            first_card=LocatorsForWidgets.FIRST_CARD_IN_DROPDOWN_FAVORITE,
            title_first_card=LocatorsForWidgets.TITLE_FIRST_CARD_IN_FAVORITE,
            btn_in_widget=LocatorsForWidgets.BTN_IN_FAVORITE,
            remove_btn=LocatorsForWidgets.BTN_REMOVE_FIRST_CARD_IN_FAVORITE
        )
        #        Локаторы виджета "В корзину":
        self.basket_widget = MiniWidgetComponent(
            driver,
            count=LocatorsForWidgets.ICON_COUNT_IN_BASKET,
            widget=LocatorsForWidgets.ICON_WIDGET_BASKET,
            dropdown=LocatorsForWidgets.DROPDOWN_MINIBASKET,
            price=LocatorsForWidgets.FINAL_SUM_CARDS_IN_BASKET,
            first_card=LocatorsForWidgets.FIRST_CARD_IN_DROPDOWN_BASKET,
            title_first_card=LocatorsForWidgets.TITLE_FIRST_CARD_IN_BASKET,
            btn_in_widget=LocatorsForWidgets.BTN_IN_BASKET,
            remove_btn=LocatorsForWidgets.BTN_REMOVE_FIRST_CARD_IN_BASKET
        )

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

    @allure.step('Метод наведения курсора на элемент ховера")')
    def get_hover(self, locator):
        """ Универсальный метод наведению курсора на элемент, чтобы появился ховер """
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator))
        element = self.find(locator)
        ActionChains(self.driver).move_to_element(element).perform()
        return self

    @allure.step('Метод ввод текста "{value}" в поле {locator}')
    def enter_text(self, locator, value: str) -> "HeaderComponents":
        """ Универсальный метод ввода данных в любое текстовое поле """
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        self.type(locator, value)
        return self

    @allure.step('Метод раскрытия выпадающего меню_списка (ховер)')
    def open_hover(self):
        # Selenium не имеет встроенного hover, поэтому для наведения курсора на элемент (чтоб появилась выпадашка) используем ActionChains
        element = self.find(LocatorsForHeader.PHONE_ICON)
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

    @allure.step('Метод проверки наличия карточек в результирующем списке (в выпадашке)')
    def get_search_results_count(self, locator) -> int:
        """Возвращает количество найденных элементов в выпадашке"""
        #    1) Жду, когда хотя бы один элемент появится в списке (на случай долгой загрузки)
        self.find(locator)
        #    2) Возвращаю длину полученного списка
        return len(self.find_all(locator))


    #    Методы работы с виджетами (иконки "Сравнение/Избранное/Корзина"): (подумать, как их упростить)
    # @allure.step('Метод получения количества товаров в сравнении')
    # def get_compare_counter_value(self, expected_value: str = '1', timeout: int = 10) -> str:
    #     # Значение '1' здесь только для удобства, можно передать любое другое значение
    #     WebDriverWait(self.driver, 10).until(EC.text_to_be_present_in_element(LocatorsForHeader.COMPARE_COUNTER, expected_value))  # Жду, когда там появится хотя бы 1
    #     return self.get_text(LocatorsForHeader.COMPARE_COUNTER)
    #
    # @allure.step('Метод получения количества товаров в избранном')
    # def get_favorite_counter_value(self, expected_value: str = '1', timeout: int = 10) -> str:
    #     # Значение '1' здесь только для удобства, можно передать любое другое значение
    #     WebDriverWait(self.driver, 10).until(EC.text_to_be_present_in_element(LocatorsForHeader.FAVORITE_COUNTER, expected_value))  # Жду, когда там появится хотя бы 1
    #     return self.get_text(LocatorsForHeader.FAVORITE_COUNTER)
    #
    # @allure.step('Метод получения количества товаров в корзине')
    # def get_basket_counter_value(self, expected_value: str = '1', timeout: int = 10) -> str:
    #     # Значение '1' здесь только для удобства, можно передать любое другое значение
    #     WebDriverWait(self.driver, 10).until(EC.text_to_be_present_in_element(LocatorsForHeader.BASKET_COUNTER, expected_value))  # Жду, когда там появится хотя бы 1
    #     return self.get_text(LocatorsForHeader.BASKET_COUNTER)

    @allure.step('Метод получения количества товаров в сравнении')  # ВОЗМОЖНО, ТАК НОРМ БУДЕТ
    def get_counter_value_in_widget(self, locator, expected_value: str = '1', timeout: int = 10) -> str:
        # Значение '1' здесь только для удобства, можно передать любое другое значение
        WebDriverWait(self.driver, 10).until(EC.text_to_be_present_in_element(locator, expected_value))  # Жду, когда там появится хотя бы 1
        return self.get_text(locator)
