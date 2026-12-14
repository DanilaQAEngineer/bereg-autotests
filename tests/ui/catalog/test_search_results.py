import pytest
import allure

from locators.catalog.listing_locators import LocatorsForListing


@allure.feature('Страница с результатами поиска по сайту')
@allure.story('Базовые проверки страницы с результатами поиска')
@pytest.mark.smoke
def test_check_base_page_results(browser, search_results_page):
    """ Базовые проверки страницы с результатами поиска """
    search_page = search_results_page  # Фикстура с предварительными шагами: Перейти на главную страницу > Ввести запрос в поиск > Кликнуть кнопку "Искать" > Подождать загрузки страницы с результатами

    assert "/catalog/?q=" in browser.current_url, 'URL не изменился: Страница с результатами поиска не открылась'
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
@allure.story('Проверка кнопки "Загрузить ещё"')
@pytest.mark.smoke
def test_click_load_more_cards_btn(browser, search_results_page):
    """ Проверить, что по клику кнопки "Загрузить ещё" на странице появляется +21 карточка товара """
    search_page = search_results_page  # Фикстура с предварительными шагами: Перейти на главную страницу > Ввести запрос в поиск > Кликнуть кнопку "Искать" > Подождать загрузки страницы с результатами

    count_cards_before = search_results_page.get_count_elements(LocatorsForListing.PRODUCT_CARDS)

    (
        search_page.click_element(LocatorsForListing.BTN_LOAD_MORE_CARDS)
        .wait_visible_element(LocatorsForListing.PAGE_2_IN_PAGINATION)  # Жду переключение страницы 2 в пагинации (значит, что клик по "Загрузить ещё" корректно отработал)
    )

    count_cards_after = search_results_page.get_count_elements(LocatorsForListing.PRODUCT_CARDS)

    assert count_cards_after == count_cards_before + 21, \
        f'Ожидали увеличение на 21 карточку: было = {count_cards_before}, стало = {count_cards_after}'


@allure.feature('Страница с результатами поиска по сайту')
@allure.story('Проверка пагинации')
@pytest.mark.smoke
def test_click_btn_next_prev_page_in_pagination(browser, search_results_page):
    """ Проверить, что по клику кнопок "< 1,2,3... >" отображается следующая/предыдущая страница с карточками """
    search_page = search_results_page  # Фикстура с предварительными шагами: Перейти на главную страницу > Ввести запрос в поиск > Кликнуть кнопку "Искать" > Подождать загрузки страницы с результатами

    (
        search_page.click_element(LocatorsForListing.BTN_NEXT_PAGE_IN_PAGINATION)
        .wait_visible_element(LocatorsForListing.PAGE_2_IN_PAGINATION)  # Жду переключение страницы 2 в пагинации (значит, что клик по ">" корректно отработал)
    )
    assert "PAGEN_2=2" in browser.current_url, 'URL не изменился: Переход на стр. 2 не произошёл'

    (
        search_page.click_element(LocatorsForListing.BTN_NEXT_PAGE_IN_PAGINATION)
        .wait_visible_element(LocatorsForListing.PAGE_3_IN_PAGINATION)  # Жду переключение страницы 3 в пагинации (значит, что клик по ">" корректно отработал)
    )
    assert "PAGEN_2=3" in browser.current_url, 'URL не изменился: Переход на стр. 3 не произошёл'

    (
        search_page.click_element(LocatorsForListing.BTN_PREV_PAGE_IN_PAGINATION)
        .wait_visible_element(LocatorsForListing.PAGE_2_IN_PAGINATION)  # Жду переключение страницы 2 в пагинации (значит, что клик по "<" корректно отработал)
    )
    assert "PAGEN_2=2" in browser.current_url, 'URL не изменился: Переход на стр. 2 не произошёл'


@allure.feature('Страница с результатами поиска по сайту')
@allure.story('Проверка сортировки')
@pytest.mark.smoke
def test_search_results_asc_sorting_by_price(search_results_page):
    """ Проверить, что на странице с результатами поиска корректно работает ASC-сортировка "Сначала дешёвые" (дешёвые > дорогие) """
    search_page = search_results_page  # Фикстура с предварительными шагами: Перейти на главную страницу > Ввести запрос в поиск > Кликнуть кнопку "Искать" > Подождать загрузки страницы с результатами

    (
        search_page.sort_panel.click_element(LocatorsForListing.SORT_DROPDOWN_ON_RESULT_SEARCH_PAGE)
        .wait_visible_element(LocatorsForListing.DROPDOWN_SORT_DROPDOWN_ON_RESULT_SEARCH_PAGE)  # Жду появления вып.списка с параметрами сортировки
        .click_element(LocatorsForListing.SELECT_ASC_SORT_BY_PRICE_IN_DROPDOWN)  # В выпадающем списке выбираю параметр сортировки "Сначала дешёвые"
        .wait_visible_element(LocatorsForListing.PRODUCT_CARDS)  # Ждём перерисовки карточек на странице после смены сортировки
    )

    prices = search_results_page.sort_panel.get_all_prices_as_floats()  # Получаем список цен в карточках на странице

    assert len(prices) > 0, 'На странице нет ни одной карточки с ценой'
    assert prices == sorted(prices, reverse=False), f'Карточки товаров НЕ отсортированы по возрастанию: \nожидали: {sorted(prices, reverse=False)},\nполучили: {prices}'


@allure.feature('Страница с результатами поиска по сайту')
@allure.story('Проверка сортировки')
@pytest.mark.xfail(reason="Баг сайта: сортировка DESC работает некорректно (в выборку попадают карточки, не соответствующие сортировке)")
def test_search_results_desc_sorting_by_price(search_results_page):
    """ Проверить, что на странице с результатами поиска корректно работает DESC-сортировка "Сначала дорогие" (дорогие > дешёвые) """
    search_page = search_results_page  # Фикстура с предварительными шагами: Перейти на главную страницу > Ввести запрос в поиск > Кликнуть кнопку "Искать" > Подождать загрузки страницы с результатами

    (
        search_page.sort_panel.click_element(LocatorsForListing.SORT_DROPDOWN_ON_RESULT_SEARCH_PAGE)
        .wait_visible_element(LocatorsForListing.DROPDOWN_SORT_DROPDOWN_ON_RESULT_SEARCH_PAGE)  # Жду появления вып.списка с параметрами сортировки
        .click_element(LocatorsForListing.SELECT_DESC_SORT_BY_PRICE_IN_DROPDOWN)  # В выпадающем списке выбираю параметр сортировки "Сначала дорогие"
        .wait_visible_element(LocatorsForListing.PRODUCT_CARDS)  # Ждём перерисовки карточек на странице после смены сортировки
    )

    prices = search_results_page.sort_panel.get_all_prices_as_floats()  # Получаем список цен в карточках на странице

    assert len(prices) > 0, 'На странице нет ни одной карточки с ценой'
    assert prices == sorted(prices, reverse=True), f'Карточки товаров НЕ отсортированы по убыванию: \nожидали: {sorted(prices, reverse=True)},\nполучили: {prices}'


@allure.feature('Страница с результатами поиска по сайту')
@allure.story('Проверка сортировки')
@pytest.mark.smoke
def test_search_results_asc_sorting_by_alphabet(search_results_page):
    """ Проверить, что на странице с результатами поиска корректно работает ASC-сортировка по алфавиту "С начала алфавита" (А > Я) """
    search_page = search_results_page  # Фикстура с предварительными шагами: Перейти на главную страницу > Ввести запрос в поиск > Кликнуть кнопку "Искать" > Подождать загрузки страницы с результатами

    (
        search_page.sort_panel.click_element(LocatorsForListing.SORT_DROPDOWN_ON_RESULT_SEARCH_PAGE)
        .wait_visible_element(LocatorsForListing.DROPDOWN_SORT_DROPDOWN_ON_RESULT_SEARCH_PAGE)  # Жду появления вып.списка с параметрами сортировки
        .click_element(LocatorsForListing.SELECT_ASC_SORT_BY_ALPHABET_IN_DROPDOWN)  # В выпадающем списке выбираю параметр сортировки "С начала алфавита"
        .wait_visible_element(LocatorsForListing.PRODUCT_CARDS)  # Ждём перерисовки карточек на странице после смены сортировки
    )

    titles = search_results_page.sort_panel.get_all_product_titles()  # Получаем список названий в карточках на странице

    assert len(titles) > 0, 'На странице нет ни одной карточки с названием'
    # Сортирую без учёта регистра (key=str.lower)
    assert titles == sorted(titles, key=str.lower, reverse=False), \
        f'Названия НЕ отсортированы по алфавиту (А-Я): ожидали = {sorted(titles, key=str.lower, reverse=False)}, получили = {titles}'


@allure.feature('Страница с результатами поиска по сайту')
@allure.story('Проверка сортировки')
@pytest.mark.smoke
def test_search_results_desc_sorting_by_alphabet(search_results_page):
    """ Проверить, что на странице с результатами поиска корректно работает DESC-сортировка по алфавиту "С конца алфавита" (Я > А) """
    search_page = search_results_page  # Фикстура с предварительными шагами: Перейти на главную страницу > Ввести запрос в поиск > Кликнуть кнопку "Искать" > Подождать загрузки страницы с результатами

    (
        search_page.sort_panel.click_element(LocatorsForListing.SORT_DROPDOWN_ON_RESULT_SEARCH_PAGE)
        .wait_visible_element(LocatorsForListing.DROPDOWN_SORT_DROPDOWN_ON_RESULT_SEARCH_PAGE)  # Жду появления вып.списка с параметрами сортировки
        .click_element(LocatorsForListing.SELECT_DESC_SORT_BY_ALPHABET_IN_DROPDOWN)  # В выпадающем списке выбираю параметр сортировки "С конца алфавита"
        .wait_visible_element(LocatorsForListing.PRODUCT_CARDS)  # Ждём перерисовки карточек на странице после смены сортировки
    )

    titles = search_results_page.sort_panel.get_all_product_titles()  # Получаем список названий в карточках на странице
    print(f'Названия карточек: {titles}')

    assert len(titles) > 0, 'На странице нет ни одной карточки с названием'
    # Сортирую без учёта регистра (key=str.lower)
    assert titles == sorted(titles, key=str.lower, reverse=True), \
        f'Названия НЕ отсортированы по алфавиту (Я-А): ожидали = {sorted(titles, key=str.lower, reverse=True)}, получили = {titles}'


### как время будет, добавить больше кейсов для сортировки/фильтрации: покрыть все параметры ###