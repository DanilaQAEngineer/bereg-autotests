import pytest

from config.settings import settings

from pages.cart.cart_page import Basket
from pages.checkout.checkout_page import CheckoutPage
from pages.catalog.listing_page import ListingPage
from pages.components.header import HeaderComponents

from locators.components.product_card_locators import LocatorsForProductCard
from locators.cart.cart_locators import LocatorsForCart
from locators.checkout.checkout_locators import LocatorsForCheckout
from pages.components.header import LocatorsForHeader


@pytest.fixture
def fixture_for_checkout_testing(browser):
    """
    Фикстура для тестирования раздела "Оформление заказа" с предварительными шагами:
         1. Перейти на страницу с товарами
         2. Добавить товар в корзину
         3. Перейти в корзину
         4. Нажать кнопку "Перейти к оформлению"
         * Подождать полной загрузки страницы раздела
     """
    header = HeaderComponents(browser)
    listing = ListingPage(browser)
    cart = Basket(browser)
    checkout = CheckoutPage(browser)
    browser.get(f'{settings.base_url}/catalog/aerolodki/')

    (
        listing.product_card.click_element(LocatorsForProductCard.IN_BASKET_BUTTON)
        .wait_visible_element(LocatorsForProductCard.NOTIFICATION_AFTER_ADDED_IN_BASKET)  # Жду появление уведомления об успешном добавлении товара в корзину
    )

    header.click_element(LocatorsForHeader.BASKET_WIDGET_ICON)  # Предусловие: Перейти в корзину (рабочая альтернатива -- browser.get(f'{settings.base_url}/basket/'))

    (
        cart.click_element(LocatorsForCart.BUTTON_OFORMLENIE)
        .wait_visible_element(LocatorsForCheckout.INPUT_ENTER_PHONE_1)  # Жду полной загрузки страницы раздела: когда в блоке "Покупатель" появится поле "Телефон"
    )

    return checkout
