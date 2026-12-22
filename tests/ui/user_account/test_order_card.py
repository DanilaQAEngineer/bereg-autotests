import pytest
import allure

from locators.user_account.account_locators import LocatorsForAccount


@allure.feature('Личный кабинет')
@allure.story('Таб "Заказы" > Карточка заказа: Базовые проверки карточки заказа')
@pytest.mark.smoke
def test_base_checks_orders_tab_in_user_account(browser, open_card_order):
    """ Базовые проверки карточки заказа """
    card_page = open_card_order  # Прокидываю фикстуру (3 в 1): Авторизация на сайте > Переход в ЛК: Заказы > Переход в карточку заказа

    assert "/personal/orders/9" in browser.current_url, 'Переход на страницу карточки заказа не произошел'
    assert card_page.is_visible_element(LocatorsForAccount.BREADCRUMBS_IN_USER_ACCOUNT), 'Хлебных крошек на странице карточки заказа нет'
    fact_title = card_page.check_text(LocatorsForAccount.TITLE_IN_TAB).lower()
    assert "заказ №9" in fact_title, f'Ожидали заголовок про "заказ №9", получили: {fact_title}'
    assert card_page.is_visible_element(LocatorsForAccount.BTN_ASK_QUESTION_IN_ORDER_CARD), 'Кнопки "Задать вопрос" на странице карточки заказа нет'
    assert card_page.is_visible_element(LocatorsForAccount.BLOCK_POKUPATEL_IN_ORDER_CARD), 'Блока "Покупатель" на странице карточки заказа нет'
    name_btn_before_click = card_page.check_text(LocatorsForAccount.BTN_PODROBNEE_IN_BLOCK_POKUPATEL_IN_ORDER_CARD).lower()
    assert "подробнее" in name_btn_before_click, f'Ожидали название кнопки "подробнее", получили: {name_btn_before_click}'
    card_page.click_element(LocatorsForAccount.BTN_PODROBNEE_IN_BLOCK_POKUPATEL_IN_ORDER_CARD)
    name_btn_after_click = card_page.check_text(LocatorsForAccount.BTN_PODROBNEE_IN_BLOCK_POKUPATEL_IN_ORDER_CARD).lower()
    assert "свернуть" in name_btn_after_click, f'Ожидали название кнопки "свернуть", получили: {name_btn_after_click}'
    assert card_page.is_visible_element(LocatorsForAccount.BLOCK_OPLATA_IN_ORDER_CARD), 'Блока "Способ оплаты" на странице карточки заказа нет'
    assert card_page.is_visible_element(LocatorsForAccount.BLOCK_DOSTAVKA_IN_ORDER_CARD), 'Блока "Способ доставки" на странице карточки заказа нет'
    assert card_page.is_visible_element(LocatorsForAccount.BLOCK_ITEM_IN_ORDER_CARD), 'Блока с товаром на странице карточки заказа нет'
    assert card_page.is_visible_element(LocatorsForAccount.TITLE_IN_BLOCK_ITEM_IN_ORDER_CARD), 'Названия товара в блоке с товаром карточки заказа нет'
    assert card_page.is_visible_element(LocatorsForAccount.BTN_IN_FAV_IN_BLOCK_ITEM_IN_ORDER_CARD), 'В блоке с товаром карточки нет кнопки "В избранное"'
    assert card_page.is_visible_element(LocatorsForAccount.BLOCK_ITOGO_IN_ORDER_CARD), 'Блока "Итого" на странице карточки заказа нет'
    assert card_page.is_visible_element(LocatorsForAccount.BTN_REPEAT_IN_ORDER_CARD), 'Кнопки "Повторить заказ" в блоке "Итого" нет'
    assert card_page.is_visible_element(LocatorsForAccount.BTN_NAZAD_QUESTION_IN_ORDER_CARD), 'Кнопки "Назад к списку" на странице карточки заказа нет'


###
# Кейсы:
# (1) По клику "Заказы" в ХК редиректит на "personal/orders";
# (2) По клику "Назад к списку редиректит на "personal/orders";
# (3) По клику на название карточки редиректит на "/catalog/"
# (4) По клику "Задать вопрос" открывается модалка "Задать вопрос по заказу"
# (5) По клику "В избранное" товар добавляется в избранное: появляется уведомление + в иконке появляется кол-во товаров
# (6) По клику "Повторить заказ" редиректит на "/basket/"
###


# @allure.feature('')
# @allure.story('')
# @pytest.mark.smoke
# def test_repeat_order(browser, open_orders_tab):
#     """ Проверить, что по клику кнопки "Повторить заказ" в карточке товара открывается корзина """
#     orders = open_orders_tab  # Прокидываю фикстуру (2 в 1): Авторизация с действительными данными + Переход в ЛК: Заказы
#
#     (
#         orders.click_element(LocatorsForAccount.ORDER_CARD)  # Кликаю первую карточку заказа
#         .wait_visible_element(LocatorsForAccount.BTN_REPEAT_ORDER)  # Жду загрузки страницы: Появления кнопки "Повторить заказ"
#     )
#
#     url_before_click_repeat_order_btn = authorized_user.current_url#; print(f"\nURL до применения фильтров: {url_before_click_repeat_order_btn}")
#
#     (
#         account.click_repeat_order_in_order_card()  # Кликаю кнопку "Повторить заказ"
#     )
#
#     url_after_click_repeat_order_btn = authorized_user.current_url  # ; print(f"\nURL до применения фильтров: {url_after_click_repeat_order_btn}")
#
#     #assert url_before_click_repeat_order_btn != url_after_click_repeat_order_btn, 'URL не изменился после клика кнопки "Повторить заказ": корзина не открылась'
#     assert "/basket/" in authorized_user.current_url, 'Переход в корзину по кнопке "Повторить заказ" не произошел'
#
#
# @allure.feature('')
# @allure.story('')
# @pytest.mark.smoke
# def test_ask_question_in_order_card(authorized_user):
#     """ Проверить, что по клику кнопки "Задать вопрос" открывается модалка "Задать вопрос по заказу" """
#     account = AccountPage(authorized_user)  # Прокидываю фикстуру, в которой уже прописали корректную авторизацию
#     modals = ModalsComponent(authorized_user)
#
#     #    Переходим в ЛК (таб "Заказы")
#     (
#         account.open_account_page()  # Открываем ЛК
#         .click_tab_orders()  # Кликаем по табу "Заказы"
#         .click_card_order()  # Кликаю первую карточку заказа
#         .click_ask_question_in_order_card()  # Кликаю на кнопку "Задать вопрос"
#     )
#
#     title_in_modal = modals.check_title_in_ask_question_modal(); print(f'Заголовок в модалке:{title_in_modal}')
#
#     assert modals.is_ask_question_modal_in_order_card_visible(), 'Модалка "Задать вопрос по заказу" не открылась'
#     assert title_in_modal != '', 'Заголовок в модалке "Задать вопрос по заказу" пустой'
