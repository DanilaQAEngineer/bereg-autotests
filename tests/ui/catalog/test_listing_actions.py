import pytest
import allure

from locators.components.product_card_locators import LocatorsForProductCard

from pages.catalog.listing_page import ListingPage
from pages.components.header import HeaderComponents


    # ==================================================================================================================
    # СРАВНЕНИЕ :
    # ==================================================================================================================
@allure.feature('Страница раздела каталога')
@allure.story('Проверить, что после добавления товара в сравнение на странице появляется уведомление об успешности добавления и в виджете хедера появляется иконка с количеством товаров в сравнении')
@pytest.mark.smoke
def test_add_card_in_compare(browser, open_catalog_page):
    """
        Проверить, что:
            1) после добавления товара в сравнение на странице появляется уведомление об успешности добавления
            2) количество товаров в виджете сравнения меняется (появляется иконка с количеством)
    """
    header = HeaderComponents(browser)
    page = open_catalog_page  # Фикстура с предварительными шагами: Перейти на страницу каталога > Подождать появления заголовка

    (
        page.product_card.click_element(LocatorsForProductCard.BTN_ADDED_CARD_IN_COMPARE)
        .wait_visible_element(LocatorsForProductCard.NOTICE_AFTER_ADDED_CARD)
    )
    assert "в сравнении" in page.product_card.check_text(LocatorsForProductCard.TITLE_NOTICE_AFTER_ADDED_CARD).lower(), \
        f'Ожидали уведомление про "в сравнении", получили: "{page.product_card.check_text(LocatorsForProductCard.TITLE_NOTICE_AFTER_ADDED_CARD).lower()}"'

    (
        page.product_card.click_element(LocatorsForProductCard.BTN_CLOSE_NOTICE)  # Закрываю уведомление
        .is_invisible_element(LocatorsForProductCard.NOTICE_AFTER_ADDED_CARD)  # Жду исчезновения уведомления об успешности добавления товара в сравнение
    )
    assert header.is_visible_element(header.compare_widget.count), 'Иконки с количеством товаров в виджете "В сравнении" не появилось'
    assert int(header.check_text(header.compare_widget.count)) > 0, 'Счетчик в виджете "В сравнении" пустой'


@allure.feature('Страница раздела каталога')
@allure.story('Проверить, что по клику на уведомление редиректит на страницу раздела "В сравнении"')
@pytest.mark.smoke
def test_click_notice_after_added_card_in_compare(browser, open_catalog_page):
    """ Проверить, что по клику на уведомление редиректит на страницу раздела "В сравнении" """
    header = HeaderComponents(browser)
    page = open_catalog_page  # Фикстура с предварительными шагами: Перейти на страницу каталога > Подождать появления заголовка

    (
        page.product_card.click_element(LocatorsForProductCard.BTN_ADDED_CARD_IN_COMPARE)
        .wait_visible_element(LocatorsForProductCard.NOTICE_AFTER_ADDED_CARD)
        .click_element(LocatorsForProductCard.NOTICE_AFTER_ADDED_CARD)  # Клик по уведомлению
    )
    assert "/catalog/compare.php" in browser.current_url, 'Переход на страницу "В сравнение" не произошел'


    # ==================================================================================================================
    # ИЗБРАННОЕ :
    # ==================================================================================================================
@allure.feature('Страница раздела каталога')
@allure.story('Проверить, что после добавления товара в избранное на странице появляется уведомление об успешности добавления и в виджете хедера появляется иконка с количеством товаров в избранном')
@pytest.mark.smoke
def test_add_card_in_favorite(browser, open_catalog_page):
    """
        Проверить, что:
            1) после добавления товара в избранное на странице появляется уведомление об успешности добавления
            2) количество товаров в виджете избранное меняется (появляется иконка с количеством)
    """
    header = HeaderComponents(browser)
    page = open_catalog_page  # Фикстура с предварительными шагами: Перейти на страницу каталога > Подождать появления заголовка

    (
        page.product_card.click_element(LocatorsForProductCard.BTN_ADDED_CARD_IN_FAVORITE)
        .wait_visible_element(LocatorsForProductCard.NOTICE_AFTER_ADDED_CARD)
    )
    assert "в избранном" in page.product_card.check_text(LocatorsForProductCard.TITLE_NOTICE_AFTER_ADDED_CARD).lower(), \
        f'Ожидали уведомление про "в избранном", получили: "{page.product_card.check_text(LocatorsForProductCard.TITLE_NOTICE_AFTER_ADDED_CARD).lower()}"'

    (
        page.product_card.click_element(LocatorsForProductCard.BTN_CLOSE_NOTICE)  # Закрываю уведомление
        .is_invisible_element(LocatorsForProductCard.NOTICE_AFTER_ADDED_CARD)  # Жду исчезновения уведомления об успешности добавления товара в избранное
    )
    assert header.is_visible_element(header.favorite_widget.count), 'Иконки с количеством товаров в виджете "В избранном" не появилось'
    assert int(header.check_text(header.favorite_widget.count)) > 0, 'Счетчик в виджете "В избранном" пустой'


@allure.feature('Страница раздела каталога')
@allure.story('Проверить, что по клику на уведомление редиректит на страницу раздела "Избранное"')
@pytest.mark.smoke
def test_click_notice_after_added_card_in_favorite(browser, open_catalog_page):
    """ Проверить, что по клику на уведомление редиректит на страницу раздела "Избранное" """
    header = HeaderComponents(browser)
    page = open_catalog_page  # Фикстура с предварительными шагами: Перейти на страницу каталога > Подождать появления заголовка

    (
        page.product_card.click_element(LocatorsForProductCard.BTN_ADDED_CARD_IN_FAVORITE)
        .wait_visible_element(LocatorsForProductCard.NOTICE_AFTER_ADDED_CARD)
        .click_element(LocatorsForProductCard.NOTICE_AFTER_ADDED_CARD)  # Клик по уведомлению
    )
    assert "/personal/favorite/" in browser.current_url, 'Переход на страницу "Избранное" не произошел'


    # ==================================================================================================================
    # КОРЗИНА :
    # ==================================================================================================================
@allure.feature('Страница раздела каталога')
@allure.story('Проверить, что после добавления товара в корзину на странице появляется уведомление об успешности добавления и в виджете хедера появляется иконка с количеством товаров в корзине')
@pytest.mark.smoke
def test_add_card_in_basket(browser, open_catalog_page):
    """
        Проверить, что:
            1) после добавления товара в корзину на странице появляется уведомление об успешности добавления
            2) количество товаров в виджете корзины меняется (появляется иконка с количеством)
    """
    header = HeaderComponents(browser)
    page = open_catalog_page  # Фикстура с предварительными шагами: Перейти на страницу каталога > Подождать появления заголовка

    (
        page.product_card.click_element(LocatorsForProductCard.BTN_ADDED_CARD_IN_BASKET)
        .wait_visible_element(LocatorsForProductCard.NOTICE_AFTER_ADDED_CARD)
    )
    assert "в корзине" in page.product_card.check_text(LocatorsForProductCard.TITLE_NOTICE_AFTER_ADDED_CARD).lower(), \
        f'Ожидали уведомление про "в корзине", получили: "{page.product_card.check_text(LocatorsForProductCard.TITLE_NOTICE_AFTER_ADDED_CARD).lower()}"'

    (
        page.product_card.click_element(LocatorsForProductCard.BTN_CLOSE_NOTICE)  # Закрываю уведомление
        .is_invisible_element(LocatorsForProductCard.NOTICE_AFTER_ADDED_CARD)  # Жду исчезновения уведомления об успешности добавления товара в корзину
    )
    assert header.is_visible_element(header.basket_widget.count), 'Иконки с количеством товаров в виджете "Корзина" не появилось'
    assert int(header.check_text(header.basket_widget.count)) > 0, 'Счетчик в виджете "Корзина" пустой'


@allure.feature('Страница раздела каталога')
@allure.story('Проверить, что по клику на уведомление редиректит на страницу раздела "Корзина"')
@pytest.mark.smoke
def test_click_notice_after_added_card_in_basket(browser, open_catalog_page):
    """ Проверить, что по клику на уведомление редиректит на страницу раздела "Корзина" """
    header = HeaderComponents(browser)
    page = open_catalog_page  # Фикстура с предварительными шагами: Перейти на страницу каталога > Подождать появления заголовка

    (
        page.product_card.click_element(LocatorsForProductCard.BTN_ADDED_CARD_IN_BASKET)
        .wait_visible_element(LocatorsForProductCard.NOTICE_AFTER_ADDED_CARD)
        .click_element(LocatorsForProductCard.NOTICE_AFTER_ADDED_CARD)  # Клик по уведомлению
    )
    assert "/basket/" in browser.current_url, 'Переход на страницу "Корзина" не произошел'
