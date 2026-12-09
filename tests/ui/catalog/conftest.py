import pytest

from config.settings import settings

from locators.catalog.listing_locators import LocatorsForListing

from pages.components.header import HeaderComponents
from pages.components.auth_modal import AuthModalComponent
from pages.catalog.listing_page import ListingPage


@pytest.fixture
def open_catalog_page(browser):
    """
        Фикстура с предварительными шагами до тестирования "Сравнение": Перейти на страницу каталога > Подождать появления заголовка
    """
    header = HeaderComponents(browser)
    page = ListingPage(browser)

    browser.get(f'{settings.base_url}/catalog/aksessuary1/')

    page.product_card.wait_visible_element(LocatorsForListing.TITLE_IN_CATALOG)

    return page
