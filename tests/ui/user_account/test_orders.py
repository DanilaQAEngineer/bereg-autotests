import pytest
import allure

from locators.user_account.account_locators import LocatorsForAccount
from locators.cart.cart_locators import LocatorsForCart


@allure.feature('Личный кабинет')
@allure.story('Таб "Заказы": Базовые проверки страницы раздела')
@pytest.mark.smoke
def test_base_checks_orders_tab_in_user_account(browser, open_orders_tab):
    """ Базовые проверки таба "Заказы" """
    orders_page = open_orders_tab  # Прокидываю фикстуру (2 в 1): Авторизация на сайте + Переход в ЛК: Заказы

    assert "/personal/orders/" in browser.current_url, 'Переход на страницу раздела "Заказы" не произошел'
    assert orders_page.is_visible_element(LocatorsForAccount.BREADCRUMBS_IN_USER_ACCOUNT), 'Хлебных крошек на странице раздела "Заказы" нет'
    fact_title = orders_page.check_text(LocatorsForAccount.TITLE_IN_TAB).lower()
    assert "заказы" in fact_title, f'Ожидали заголовок про "заказы", получили: {fact_title}'
    assert orders_page.is_visible_element(LocatorsForAccount.FILTERS_PANEL), 'Меню фильтров на странице раздела "Заказы" нет'
    assert orders_page.is_visible_element(LocatorsForAccount.SORT_STATUS_ORDER), 'Фильтрации по статусу заказа на странице раздела "Заказы" нет'
    assert orders_page.is_visible_element(LocatorsForAccount.SORT_STATUS_PAYMENT), 'Фильтрации по статусу оплаты на странице раздела "Заказы" нет'
    assert orders_page.is_visible_element(LocatorsForAccount.SORT_PERIOD), 'Фильтрации по времени на странице раздела "Заказы" нет'
    assert orders_page.is_visible_element(LocatorsForAccount.ORDER_CARD), 'Карточек предыдущих заказов на странице раздела "Заказы" нет'

    orders_page.click_element(LocatorsForAccount.SORT_STATUS_ORDER)
    assert orders_page.is_visible_element(LocatorsForAccount.DROPDOWN_STATUS_ORDER), 'По клику на "Статус заказа" не появилось выпадающего списка с параметрами фильтра'

    orders_page.click_element(LocatorsForAccount.SORT_STATUS_PAYMENT)
    assert orders_page.is_visible_element(LocatorsForAccount.DROPDOWN_STATUS_PAYMENT), 'По клику на "Статус оплаты" не появилось выпадающего списка с параметрами фильтра'

    orders_page.click_element(LocatorsForAccount.SORT_PERIOD)
    assert orders_page.is_visible_element(LocatorsForAccount.DROPDOWN_PERIOD), 'По клику на "Период" не появилось выпадающего списка с параметрами фильтра'


@allure.feature('Личный кабинет')
@allure.story('Таб "Заказы": Переход в корзину')
@pytest.mark.smoke
def test_open_basket_page(browser, open_orders_tab):
    """ Проверить, что по клику "Повторить заказ" редиректит в корзину """
    orders_page = open_orders_tab  # Прокидываю фикстуру (2 в 1): Авторизация на сайте + Переход в ЛК: Заказы

    (
        orders_page.click_element(LocatorsForAccount.BTN_REPEAT_ORDER)
        .wait_visible_element(LocatorsForCart.TITLE_ON_PAGE)  # Жду появления заголовка на странице
    )

    assert "/basket/" in browser.current_url, 'Переход в корзину не произошел'
    fact_title = orders_page.check_text(LocatorsForCart.TITLE_ON_PAGE).lower()
    assert "корзина" in fact_title, f'Ожидали заголовок про "заказы", получили: {fact_title}'


@allure.feature('Личный кабинет')
@allure.story('Таб "Заказы": Переход в карточку заказа')
@pytest.mark.smoke
def test_open_order_card_page(browser, open_orders_tab):
    """ Проверить, что по клику на карточку редиректит на страницу карточки заказа """
    orders_page = open_orders_tab  # Прокидываю фикстуру (2 в 1): Авторизация на сайте + Переход в ЛК: Заказы

    (
        orders_page.click_element(LocatorsForAccount.ORDER_CARD)  # Кликаю_Перехожу в карточку заказа
        .wait_visible_element(LocatorsForAccount.TITLE_IN_TAB)  # Жду появления заголовка на странице
    )

    assert "/personal/orders/9" in browser.current_url, 'Переход на страницу карточки заказа не произошел'
    fact_title = orders_page.check_text(LocatorsForAccount.TITLE_IN_TAB).lower()
    assert "заказ №9" in fact_title, f'Ожидали заголовок про "заказ №9", получили: {fact_title}'


@allure.feature('Личный кабинет')
@allure.story('Таб "Заказы": Проверка работы фильтров')
@pytest.mark.smoke
def test_orders_filters(browser, open_orders_tab):
    """ Проверить работу фильтров в разделе "Заказы" """
    orders_page = open_orders_tab  # Прокидываю фикстуру (2 в 1): Авторизация на сайте + Переход в ЛК: Заказы

    (
        orders_page.click_element(LocatorsForAccount.SORT_STATUS_ORDER)  # Кликаем по дропдауну "Статус заказа"
        .wait_visible_element(LocatorsForAccount.DROPDOWN_STATUS_ORDER)  # Жду появления дропдауна
        .click_element(LocatorsForAccount.SELECT_STATUS_BY_OTMENA)  # Выбираю параметр "Отменен"
        .click_element(LocatorsForAccount.SORT_STATUS_PAYMENT)  # Кликаем по дропдауну "Статус оплаты"
        .wait_visible_element(LocatorsForAccount.DROPDOWN_STATUS_PAYMENT)  # Жду появления дропдауна
        .click_element(LocatorsForAccount.SELECT_STATUS_BY_DONT_PAYMENT)  # Выбираю параметр "Не оплачен"
        .click_element(LocatorsForAccount.SORT_PERIOD)  # Кликаем по дропдауну "Период"
        .wait_visible_element(LocatorsForAccount.DROPDOWN_PERIOD)  # Жду появления дропдауна
        .click_element(LocatorsForAccount.SELECT_2026_PERIOD)  # Выбираю параметр "2026"
    )

    assert "filter_canceled" in browser.current_url, 'В URL отсутствует query-параметр "filter_canceled": фильтр "Статус заказа" не применился'
    assert "filter_payed" in browser.current_url, 'В URL отсутствует query-параметр "filter_payed": фильтр "Статус оплаты" не применился'
    assert "filter_date_from" in browser.current_url, 'В URL отсутствует query-параметр "filter_date_from": фильтр "Период" не применился'
    assert "filter_date_to" in browser.current_url, 'В URL отсутствует query-параметр "filter_date_to": фильтр "Период" не применился'

    statuses = orders_page.get_all_order_statuses(LocatorsForAccount.ORDER_STATUS_IN_CARD)
    for status in statuses:
        assert status == 'Отменен', f'После фильтрации на странице раздела есть заказ со статусом != "Отменен": {status}'

    titles = orders_page.get_all_titles(LocatorsForAccount.TITLE_ORDER_CARD)
    for title in titles:
        assert "2026" in title, f'После фильтрации на странице раздела есть карточки != "2026": {title}'


@allure.feature('Личный кабинет')
@allure.story('Таб "Заказы": Проверка пустой страницы')
@pytest.mark.smoke
def test_check_empty_orders_page(open_orders_tab):
    """ Проверить, что если нет заказов, соответствующиих параметрам фильтрации, то отображается пустая страница с текстовкой: "Нет заказов, удовлетворяющих условиям" """
    orders_page = open_orders_tab  # Прокидываю фикстуру (2 в 1): Авторизация на сайте + Переход в ЛК: Заказы

    (
        orders_page.click_element(LocatorsForAccount.SORT_STATUS_ORDER)  # Кликаем по дропдауну "Статус заказа"
        .wait_visible_element(LocatorsForAccount.DROPDOWN_STATUS_ORDER)  # Жду появления дропдауна
        .click_element(LocatorsForAccount.SELECT_STATUS_BY_VYPOLNEN)  # Выбираю параметр "Выполнен"
        .wait_visible_element(LocatorsForAccount.TEXT_EMPTY_PAGE_ORDERS)  # Жду появления уведомления: "Нет заказов, удовлетворяющих условиям"
    )

    fact_notice = orders_page.check_text(LocatorsForAccount.TEXT_EMPTY_PAGE_ORDERS).lower()
    assert "нет заказов, удовлетворяющих условиям" in fact_notice, f'Ожидали уведомление про "нет заказов, удовлетворяющих условиям", получили: {fact_notice}'
