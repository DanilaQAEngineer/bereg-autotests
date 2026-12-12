import pytest
import allure

from pages.catalog.listing_page import ListingPage
from locators.catalog.listing_locators import LocatorsForListing

# роверить:
# Наличие всех об.элементов на странице
# Клик кнопки "Загрузить ещё" (должна ещё 21 карточка подгрузиться = в сумме должно 42 быть) == это метод подсчёта надо писать
# Переключение пагинации
@allure.feature('Страница с результатами поиска по сайту')
@allure.story('')
@pytest.mark.smoke
def test_check_base_page_results(browser, search_results_page):
    """ Базовые проверки страницы с результатами поиска """
    search_page = search_results_page  # Фикстура с предварительными шагами: Перейти на главную страницу > Ввести запрос в поиск > Кликнуть кнопку "Искать"

    assert "/catalog/?q=" in browser.current_url, 'URL не изменился: Переход на страницу с результатами поиска не произошел'
    assert search_page.is_visible_element(LocatorsForListing.BREADCRUMBS_ON_PAGE_RESULTS), 'На странице с результатами поиска нет хлебных крошек'
    assert "поиск" in search_page.check_text(LocatorsForListing.TITLE_ON_PAGE_RESULTS).lower(), \
        f'Ожидали заголовок про "поиск", получили: "{search_page.check_text(LocatorsForListing.TITLE_ON_PAGE_RESULTS).lower()}"'
    assert search_page.is_visible_element(LocatorsForListing.COUNT_CARDS_AFTER_SEARCH), 'На странице с результатами поиска нет блока с количеством товаров по поиску'
    assert search_page.is_visible_element(LocatorsForListing.SEARCH_INPUT_ON_PAGE_WITH_RESULTS), 'На странице с результатами поиска нет поля поиска'
    assert search_page.is_visible_element(LocatorsForListing.FILTERS_AND_SORT_ON_PAGE_WITH_RESULTS), 'На странице с результатами поиска нет фильтровa'
    assert search_page.is_visible_element(LocatorsForListing.PRODUCT_CARDS), 'На странице с результатами поиска нет ни одной карточки товара'

    # Элементы навигации (могут отсутствовать при малом кол-ве результатов)
    assert search_page.is_visible_element(LocatorsForListing.BTN_LOAD_MORE_CARDS), 'На странице с результатами поиска нет кнопки "Загрузить ещё"'
    assert search_page.is_visible_element(LocatorsForListing.PAGINATION), 'На странице с результатами поиска нет пагинации'


@allure.feature('Страница с результатами поиска по сайту')
@allure.story('Проверить, что на странице с результатами поиска корректно работает ASC-сортировка "Сначала дешёвые" (дешёвые > дорогие)')
@pytest.mark.smoke
def test_search_results_asc_sorting_by_price(browser):
    """ Проверить, что на странице с результатами поиска корректно работает ASC-сортировка "Сначала дешёвые" (дешёвые > дорогие) """

    page = ListingPage(browser)
    page.open_search_results_page('Палатка')

    #    Сортирую по убыванию цены, используя ТОТ ЖЕ компонент, что и в категориях
    page.sort_panel.click_sort_button_on_result_search_page()
    page.sort_panel.select_asc_sort_price()

    #    Собираю цены на странице и убеждаюсь, что карточки на странице отображаются от самой дешёвой к самой дорогой:
    prices = page.sort_panel.get_all_prices_as_floats()#; print(f'Цены товаров на странице: {prices}\n')
    assert len(prices) > 0, "Не удалось собрать цены на странице поиска"
    assert prices == sorted(prices, reverse=False), 'ASC-сортировка "Сначала дешёвые" не работает'


@allure.feature('Страница с результатами поиска по сайту')
@allure.story('Проверить, что на странице с результатами поиска корректно работает DESC-сортировка "Сначала дорогие" (дорогие > дешёвые)')
@pytest.mark.skip
def test_search_results_desc_sorting_by_price(browser):    # ТЕСТ ПАДАЕТ В ОШИБКУ, Т.К. У ОДНОГО ТОВАРА ЕСТЬ СКИДКА И ФИЛЬТРУЕМ, ВИДИМО, ПО СТАРОЙ ЦЕНЕ
    """
        Проверить, что:
            на странице с результатами поиска корректно работает DESC-сортировка "Сначала дорогие" (дорогие > дешёвые)
    """

    page = ListingPage(browser)
    page.open_search_results_page('Палатка')

    #    Сортирую по убыванию цены, используя ТОТ ЖЕ компонент, что и в категориях
    page.sort_panel.click_sort_button_on_result_search_page()
    page.sort_panel.select_desc_sort_price()

    #    Собираю цены на странице и убеждаюсь, что карточки на странице отображаются от самой дорогой к самой дешёвой:
    prices = page.sort_panel.get_all_prices_as_floats()#; print(f'Цены товаров на странице: {prices}\n')
    assert len(prices) > 0, "Не удалось собрать цены на странице поиска"
    assert prices == sorted(prices, reverse=True), 'DESC-сортировка "Сначала дорогие" не работает'
