import pytest

from config.settings import settings

from locators.catalog.listing_locators import LocatorsForListing
from locators.components.header_locators import LocatorsForHeader

from pages.components.header import HeaderComponents
from pages.catalog.listing_page import ListingPage


@pytest.fixture
def open_catalog_page(browser):
    """
        Фикстура с предварительными шагами до тестирования виджетов:
            Перейти на страницу каталога > Подождать появления заголовка
    """
    header = HeaderComponents(browser)
    page = ListingPage(browser)

    browser.get(f'{settings.base_url}/catalog/aksessuary1/')

    page.product_card.wait_visible_element(LocatorsForListing.TITLE_IN_CATALOG)

    return page

@pytest.fixture
def search_results_page(browser):
    """
    Фикстура с предварительными шагами до тестирования виджетов:
            Перейти на главную страницу > Ввести запрос в поиск > Кликнуть кнопку "Искать"
    """
    header = HeaderComponents(browser)
    search_page = ListingPage(browser)

    browser.get(settings.base_url)

    (
        header.enter_text(LocatorsForHeader.SEARCH_INPUT, 'Палатка')
        .wait_visible_element(LocatorsForHeader.SEARCH_DROPDOWN)  # Жду появления дропдауна с результатами
        .click_element(LocatorsForHeader.SEARCH_BUTTON)  # Кликаю кнопку "Найти" (лупа)
    )

    search_page.wait_visible_element(LocatorsForListing.TITLE_ON_PAGE_RESULTS)  # Жду появления заголовка на странице с результатами

    return search_page
