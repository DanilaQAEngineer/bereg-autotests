import pytest

from config.settings import settings

from pages.cart.cart_page import BasketPage
from pages.catalog.listing_page import ListingPage
from pages.components.header import HeaderComponents

from pages.components.header import LocatorsForHeader
from locators.cart.cart_locators import LocatorsForCart
from locators.components.product_card_locators import LocatorsForProductCard

@pytest.fixture
def fixture_for_cart_testing(browser):
    """
    Фикстура для тестирования раздела "Корзина" с предварительными шагами:
         1. Перейти на страницу с товарами
         2. Добавить товар в корзину
         3. Перейти в корзину
         * Подождать полной загрузки страницы раздела
     """
    header = HeaderComponents(browser)
    listing = ListingPage(browser)
    cart = BasketPage(browser)
    browser.get(f'{settings.base_url}/catalog/aksessuary1/')

    (
        listing.product_card.click_element(LocatorsForProductCard.IN_BASKET_BUTTON)
        .wait_visible_element(LocatorsForProductCard.NOTIFICATION_AFTER_ADDED_IN_BASKET)  # Жду появление уведомления об успешном добавлении товара в корзину
    )

    header.click_element(LocatorsForHeader.BASKET_WIDGET_ICON)  # Предусловие: Перейти в корзину (рабочая альтернатива -- browser.get(f'{settings.base_url}/basket/'))
    cart.wait_visible_element(LocatorsForCart.TITLE_ON_PAGE)  # Жду полной прогрузки страницы: когда на ней появится заголовок

    return cart
