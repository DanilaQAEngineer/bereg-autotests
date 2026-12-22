import pytest
import allure

from locators.user_account.account_locators import LocatorsForAccount


@allure.feature('Личный кабинет')
@allure.story('Таб "Заказы" > Карточка заказа: Базовые проверки карточки заказа')
@pytest.mark.smoke
def test_base_checks_orders_tab_in_user_account(browser, open_card_order):
    """ Базовые проверки карточки заказа """
    card_page = open_card_order  # Прокидываю фикстуру (3 в 1): Авторизация на сайте + Переход в ЛК: Заказы + Переход в карточку заказа

    assert "/personal/orders/9" in browser.current_url, 'Переход на страницу карточки заказа не произошел'
    fact_title = card_page.check_text(LocatorsForAccount.TITLE_IN_TAB).lower()
    assert "заказ №9" in fact_title, f'Ожидали заголовок про "заказ №9", получили: {fact_title}'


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
