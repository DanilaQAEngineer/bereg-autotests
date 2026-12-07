import pytest
import allure

from config.settings import settings
from locators.components.header_locators import LocatorsForHeader
from pages.components.header import HeaderComponents


@allure.feature('Хедер')
@allure.story('Клик по логотипу в хедере перенаправляет на главную страницу')
@pytest.mark.smoke
def test_header_logo_navigation(browser):
    """ Тест проверяет, что по клику на лого в хедере открывается главная страница сайта https://pfbereg.ru/ """
    header = HeaderComponents(browser)
    browser.get(f'{settings.base_url}/catalog/')  # Предусловие: Открыть любую страницу != https://pfbereg.ru/

    (
        header.click_element(LocatorsForHeader.LOGO)  # Кликаю по логотипу в хедере
        .wait_visible_element(LocatorsForHeader.LOGO)  # Жду загрузки страницы: Появления на ней логотипа
    )

    assert browser.current_url.rstrip('/') == settings.base_url.rstrip('/'), \
        f'Ожидали главную {settings.base_url}, получили {browser.current_url}'


@allure.feature('Хедер')
@allure.story('Клик по городу в хедере открывается модалка "Выбрать город" в хедере открывается модалка выбора города')
@pytest.mark.smoke
def test_header_city_modal(browser):
    """ Проверить, что клик по городу в хедере открывает модалка выбора города """
    header = HeaderComponents(browser)
    browser.get(settings.base_url)  # Предусловие: Перейти на главную

    (
        header.click_element(LocatorsForHeader.CITY_BUTTON)  # Кликаю по городу в хедере
        .wait_visible_element(LocatorsForHeader.CITY_MODAL)  # Жду появления заголовка в модалке
    )

    assert header.is_visible(LocatorsForHeader.CITY_MODAL), "Модалка выбора города не открылась"
    assert "выберите город" in header.check_text(LocatorsForHeader.TITLE_CITY_MODAL).lower(), \
        f'Ожидали заголовок про "выберите город", получили: "{header.check_text(LocatorsForHeader.TITLE_CITY_MODAL).lower()}"'


@allure.feature('Хедер')
@allure.story('Проверить, что при наведении курсора на номер в хедере открывается выпадашка, в которой есть кнопка "Заказать звонок"')
@pytest.mark.smoke
def test_header_call_request_hover(browser):
    """ Тест проверяет, что при наведении курсора на номер в хедере открывается выпадашка, в которой есть кнопка "Заказать звонок" """
    header = HeaderComponents(browser)
    browser.get(settings.base_url)  # Предусловие: Перейти на главную

    # Проверяю, что до наведения курсора на номер в хедере кнопки "Заказать звонок" нет
    assert header.is_invisible_element(LocatorsForHeader.BTN_CALL_ME), 'Кнопка "Заказать звонок" видна до наведения курсора'

    (
        header.get_hover(LocatorsForHeader.PHONE_ICON)  # Навожу курсор на номер в хедере
        .wait_visible_element(LocatorsForHeader.BTN_CALL_ME)  # Жду появления кнопки "Заказать звонок"
    )

    assert header.is_visible_element(LocatorsForHeader.BTN_CALL_ME), 'Кнопка "Заказать звонок" не появилась'


@allure.feature('Хедер')
@allure.story('Проверить, что: 1) при вводе действительного значения в поисковую строку появляется выпадающий список с результатами поиска; 2) в выпадающем_результирующем списке действительно есть карточки товаров')
@pytest.mark.smoke
def test_check_search_dropdown(browser):
    """ Тест проверяет, что:
            1) при вводе действительного значения в поисковую строку появляется выпадающий список с результатами поиска
            2) в выпадающем_результирующем списке действительно есть карточки товаров
    """
    header = HeaderComponents(browser)
    browser.get(settings.base_url)  # Предусловие: Перейти на главную

    (
        header.enter_text(LocatorsForHeader.SEARCH_INPUT, 'Палатка')  # Ввожу в глобальный поиск запрос
        .wait_visible_element(LocatorsForHeader.SEARCH_RESULT_ITEMS)  # Жду прогрузки дропдауна: Когда в нём появятся карточки товаров
    )

    #    1. Проверяю, что выпадающий_результирующий список появился на странице
    assert header.is_visible_element(LocatorsForHeader.SEARCH_DROPDOWN), 'Выпадающий список с результатами поиска отсутствует'

    #    2. Проверяю, что в выпадающем_результирующем списке действительно есть карточки товаров
    count_cards_in_dropdown_results = header.get_search_results_count(LocatorsForHeader.SEARCH_RESULT_ITEMS)
    assert count_cards_in_dropdown_results > 0, 'В выпадающем_результирующем списке нет карточек товаров'


@allure.feature('Хедер')
@allure.story('Проверить, что запрос из поисковой строки удаляется по клику кнопки "х" (очистить поле)')
@pytest.mark.smoke
def test_click_clear_button_in_search(browser):
    """ Тест проверяет, что запрос из поисковой строки удаляется по клику кнопки "х" (очистить поле) """
    header = HeaderComponents(browser)
    browser.get(settings.base_url)  # Предусловие: Перейти на главную

    (
        header.enter_text(LocatorsForHeader.SEARCH_INPUT, 'Палатка')  # Предусловие: Ввести в глобальный поиск запрос
        .wait_visible_element(LocatorsForHeader.SEARCH_RESULT_ITEMS)  # *жду прогрузки дропдауна: Когда в нём появятся карточки товаров
    )

    #    Проверяю, что в поисковой строке появился запрос:
    assert header.is_visible_element(LocatorsForHeader.SEARCH_DROPDOWN), 'Под полем "Поиск" нет дропдауна с результатами поиска'
    assert header.is_field_filled(LocatorsForHeader.SEARCH_INPUT), 'В поисковой строке нет запроса'

    (
        header.click_element(LocatorsForHeader.SEARCH_CLEAR_BTN)  # Кликаю кнопку "х" в глобальном поиске
    )
    #    Проверяю, что по клику "х" запрос удалился из поисковой строки:
    assert header.check_text(LocatorsForHeader.SEARCH_INPUT).strip() == '', 'Клик по кнопке "х" не сработал: текст запроса остался в поле'
    assert header.is_invisible_element(LocatorsForHeader.SEARCH_DROPDOWN), 'После клика кнопки "х" под полем "Поиск" по-прежнему есть дропдаун с результатами поиска'
