import pytest
import allure

from locators.user_account.account_locators import LocatorsForAccount
from locators.product.product_locators import ProductLocators
from locators.cart.cart_locators import LocatorsForCart
from locators.components.modals_locators import LocatorsForModals

from pages.product.product_page import ProductPage
from pages.cart.cart_page import BasketPage
from pages.components.modals import ModalsComponent


@allure.feature('Личный кабинет')
@allure.story('Таб "Заказы" > Карточка заказа: Базовые проверки страницы карточки заказа')
@pytest.mark.smoke
def test_base_checks_order_card(browser, open_card_order):
    """ Базовые проверки страницы карточки заказа """
    card_page = open_card_order  # Прокидываю фикстуру (3 в 1): Авторизация на сайте > Переход в ЛК: Заказы > Переход в карточку заказа

    assert "/personal/orders/9" in browser.current_url, 'Переход на страницу карточки заказа не произошел'
    assert card_page.is_visible_element(LocatorsForAccount.BREADCRUMBS_IN_USER_ACCOUNT), 'Хлебных крошек на странице карточки заказа нет'
    fact_title = card_page.check_text(LocatorsForAccount.TITLE_IN_TAB).lower()
    assert "заказ №" in fact_title, f'Ожидали заголовок про "заказ №...", получили: {fact_title}'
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


@allure.feature('Личный кабинет')
@allure.story('Таб "Заказы" > Карточка заказа: Проверка навигации в ХК')
@pytest.mark.smoke
def test_click_orders_in_breadcrumbs(browser, open_card_order):
    """ Проверить, что по клику "Заказы" в ХК из карточки заказа редиректит на страницу раздела "Заказы" """
    card_page = open_card_order  # Прокидываю фикстуру (3 в 1): Авторизация на сайте > Переход в ЛК: Заказы > Переход в карточку заказа

    (
        card_page.click_element(LocatorsForAccount.ORDERS_BREADCRUMBS_IN_USER_ACCOUNT)
        .wait_visible_element(LocatorsForAccount.FILTERS_PANEL)  # Жду появления фильтров на странице раздела
    )

    assert "/personal/orders/" in browser.current_url, 'Переход на страницу раздела "Заказы" не произошел'
    fact_title = card_page.check_text(LocatorsForAccount.TITLE_IN_TAB).lower()
    assert "заказы" in fact_title, f'Ожидали заголовок про "заказы", получили: {fact_title}'


@allure.feature('Личный кабинет')
@allure.story('Таб "Заказы" > Карточка заказа: Проверка работы кнопки "Назад к списку"')
@pytest.mark.smoke
def test_click_nazad_btn(browser, open_card_order):
    """ Проверить, что по клику кнопки "Назад к списку" из карточки заказа редиректит на страницу раздела "Заказы" """
    card_page = open_card_order  # Прокидываю фикстуру (3 в 1): Авторизация на сайте > Переход в ЛК: Заказы > Переход в карточку заказа

    (
        card_page.click_element(LocatorsForAccount.BTN_NAZAD_QUESTION_IN_ORDER_CARD)
        .wait_visible_element(LocatorsForAccount.FILTERS_PANEL)  # Жду появления фильтров на странице раздела
    )

    assert "/personal/orders/" in browser.current_url, 'Переход на страницу раздела "Заказы" не произошел'
    fact_title = card_page.check_text(LocatorsForAccount.TITLE_IN_TAB).lower()
    assert "заказы" in fact_title, f'Ожидали заголовок про "заказы", получили: {fact_title}'


@allure.feature('Личный кабинет')
@allure.story('Таб "Заказы" > Карточка заказа: Проверка редиректа на страницу карточки товара в каталоге')
@pytest.mark.smoke
def test_click_title_card(browser, open_card_order):
    """ Проверить, что по клику на название карточки товара редиректит на её страницу в каталоге """
    card_page = open_card_order  # Прокидываю фикстуру (3 в 1): Авторизация на сайте > Переход в ЛК: Заказы > Переход в карточку заказа
    card_in_catalog = ProductPage(browser)

    card_page.click_element(LocatorsForAccount.TITLE_IN_BLOCK_ITEM_IN_ORDER_CARD)
    card_in_catalog.wait_visible_element(ProductLocators.TITLE_CARD)  # Жду появления заголовка на странице карточки товара

    assert "/catalog/" in browser.current_url, 'Переход на страницу карточки товара в каталоге не произошел'
    assert card_in_catalog.is_visible_element(ProductLocators.CATALOG_IN_BREADCRUMBS), 'В хлебных крошках нет раздела "Каталог"'


@allure.feature('Личный кабинет')
@allure.story('Таб "Заказы" > Карточка заказа: Проверка работы кнопки "В избранное"')
@pytest.mark.smoke
def test_click_in_favorite_btn(browser, open_card_order):
    """ Проверить, что по клику кнопки "В избранное" карточка добавляется/удаляется в/из избранное """
    card_page = open_card_order  # Прокидываю фикстуру (3 в 1): Авторизация на сайте > Переход в ЛК: Заказы > Переход в карточку заказа

    (
        card_page.click_element(LocatorsForAccount.BTN_IN_FAV_IN_BLOCK_ITEM_IN_ORDER_CARD)
        .wait_visible_element(LocatorsForAccount.NOTICE_AFTER_ADDED_IN_FAV)  # Жду появления уведомления
    )

    assert card_page.is_visible_element(LocatorsForAccount.NOTICE_AFTER_ADDED_IN_FAV), 'Уведомления о добавлении/удалении товара в/из избранное не появилось'
    fact_title_notice = card_page.check_text(LocatorsForAccount.TITLE_NOTICE_AFTER_ADDED_IN_FAV).lower()
    assert "избранн" in fact_title_notice, f'Ожидали заголовок с "...избранн...", получили: {fact_title_notice}'


@allure.feature('Личный кабинет')
@allure.story('Таб "Заказы" > Карточка заказа: Проверка редиректа в корзину')
@pytest.mark.smoke
def test_click_repeat_order_btn(browser, open_card_order):
    """ Проверить, что по клику кнопки "Повторить заказ" редиректит в корзину """
    card_page = open_card_order  # Прокидываю фикстуру (3 в 1): Авторизация на сайте > Переход в ЛК: Заказы > Переход в карточку заказа
    basket_page = BasketPage(browser)

    card_page.click_element(LocatorsForAccount.BTN_REPEAT_IN_ORDER_CARD)
    basket_page.wait_visible_element(LocatorsForCart.TITLE_ON_PAGE)  # Жду появления заголовка на странице корзины

    assert "/basket/" in browser.current_url, 'Переход в корзину не произошел'
    fact_title = card_page.check_text(LocatorsForCart.TITLE_ON_PAGE).lower()
    assert "корзина" in fact_title, f'Ожидали заголовок с "корзина", получили: {fact_title}'


@allure.feature('Личный кабинет')
@allure.story('Таб "Заказы" > Карточка заказа > Модалка "Задать вопрос по заказу": Базовые проверки')
@pytest.mark.smoke
def test_base_checks_modal_ask_question_order(browser, open_card_order):
    """ Базовые проверки модалки "Задать вопрос по заказу" """
    card_page = open_card_order  # Прокидываю фикстуру (3 в 1): Авторизация на сайте > Переход в ЛК: Заказы > Переход в карточку заказа

    #    Открываю модалку "Задать вопрос по заказу" :
    (
        card_page.click_element(LocatorsForAccount.BTN_ASK_QUESTION_IN_ORDER_CARD)  # Кликаю кнопку "Задать вопрос по заказу"
        .wait_visible_element(LocatorsForModals.TITLE_IN_MODAL_ASK_QUESTION)  # Жду появления заголовка модалки
    )

    fact_title = card_page.check_text(LocatorsForModals.TITLE_IN_MODAL_ASK_QUESTION).lower()
    assert "задать вопрос по заказу" in fact_title, f'Ожидали заголовок "задать вопрос по заказу", получили: {fact_title}'
    assert card_page.is_visible_element(LocatorsForModals.MODAL_ASK_QUESTION), 'Модалка "Задать вопрос" не появилась на странице'
    assert card_page.is_visible_element(LocatorsForModals.INPUT_NAME_IN_ASK_QUESTION), 'Поля "Ваше имя" в модалке "Задать вопрос" нет'
    assert card_page.is_visible_element(LocatorsForModals.INPUT_PHONE_IN_ASK_QUESTION), 'Поля "Телефон" в модалке "Задать вопрос" нет'
    assert card_page.is_visible_element(LocatorsForModals.INPUT_EMAIL_IN_ASK_QUESTION), 'Поля "E-Mail" в модалке "Задать вопрос" нет'
    assert card_page.is_visible_element(LocatorsForModals.INPUT_INTERESTING_ORDER_IN_ASK_QUESTION), 'Поля "Интересующий заказ" в модалке "Задать вопрос" нет'
    assert card_page.is_visible_element(LocatorsForModals.INPUT_MESSAGE_IN_ASK_QUESTION), 'Поля "Сообщение" в модалке "Задать вопрос" нет'
    assert card_page.is_visible_element(LocatorsForModals.CHECKBOX_COFIDENTIONAL_IN_ASK_QUESTION), 'Чекбокса "Продолжая, вы соглашаетесь с..." в модалке "Задать вопрос" нет'
    assert card_page.is_visible_element(LocatorsForModals.BTN_SEND_IN_ASK_QUESTION), 'Кнопки "Отправить" в модалке "Задать вопрос" нет'


@allure.feature('Личный кабинет')
@allure.story('Таб "Заказы" > Карточка заказа > Модалка "Задать вопрос по заказу": Заполнение полей')
@pytest.mark.smoke
def test_enter_data_in_modal_ask_question_order(browser, open_card_order):
    """ Заполнение полей модалки "Задать вопрос по заказу" """
    card_page = open_card_order  # Прокидываю фикстуру (3 в 1): Авторизация на сайте > Переход в ЛК: Заказы > Переход в карточку заказа
    modals = ModalsComponent(browser)  # Компонент модалки "Задать вопрос" (переиспользуется в разных разделах сайта)

    #    Открываю модалку "Задать вопрос по заказу" :
    (
        card_page.click_element(LocatorsForAccount.BTN_ASK_QUESTION_IN_ORDER_CARD)  # Кликаю кнопку "Задать вопрос по заказу"
        .wait_visible_element(LocatorsForModals.TITLE_IN_MODAL_ASK_QUESTION)  # Жду появления заголовка модалки
    )

    #    Заполняю поля модалки :
    (
        modals.clear_field(LocatorsForModals.INPUT_NAME_IN_ASK_QUESTION)  # Очищаю поле "Ваше имя"
        .clear_field(LocatorsForModals.INPUT_PHONE_IN_ASK_QUESTION)  # Очищаю поле "Телефон"
        .clear_field(LocatorsForModals.INPUT_EMAIL_IN_ASK_QUESTION)  # Очищаю поле "E-Mail"
        .enter_text(LocatorsForModals.INPUT_NAME_IN_ASK_QUESTION, 'test_name')  # Ввожу значение в поле "Ваше имя"
        .enter_text(LocatorsForModals.INPUT_PHONE_IN_ASK_QUESTION, '79295372391')  # Ввожу значение в поле "Телефон"
        .enter_text(LocatorsForModals.INPUT_EMAIL_IN_ASK_QUESTION, 'test_mail@mail.ru')  # Ввожу значение в поле "E-Mail"
        .enter_text(LocatorsForModals.INPUT_MESSAGE_IN_ASK_QUESTION, 'test_message')  # Ввожу значение в поле "Сообщение"
        .click_element(LocatorsForModals.CHECKBOX_COFIDENTIONAL_IN_ASK_QUESTION)  # Кликаю по чекбоксу согласия
    )

    assert modals.is_field_filled(LocatorsForModals.INPUT_NAME_IN_ASK_QUESTION), 'В поле "Ваше имя" отсутствует значение'
    assert modals.is_field_filled(LocatorsForModals.INPUT_PHONE_IN_ASK_QUESTION), 'В поле "Телефон" отсутствует значение'
    assert modals.is_field_filled(LocatorsForModals.INPUT_EMAIL_IN_ASK_QUESTION), 'В поле "E-Mail" отсутствует значение'
    assert modals.is_field_filled(LocatorsForModals.INPUT_INTERESTING_ORDER_IN_ASK_QUESTION), 'В поле "Интересующий заказ" отсутствует значение'
    assert modals.is_field_filled(LocatorsForModals.INPUT_MESSAGE_IN_ASK_QUESTION), 'В поле "Сообщение" отсутствует значение'
    assert modals.is_checkbox_checked(LocatorsForModals.CHECKED_CHECKBOX_COFIDENTIONAL_IN_ASK_QUESTION), 'В чекбоксе согласия не появился флажок'


@allure.feature('Личный кабинет')
@allure.story('Таб "Заказы" > Карточка заказа > Модалка "Задать вопрос по заказу": Ошибки под пустыми обязательными полями')
@pytest.mark.parametrize(
    'locator, expected_error, field_name', [
        (LocatorsForModals.ERROR_MSG_NAME_IN_ASK_QUESTION, 'заполните это поле', 'Ваше имя'),
        (LocatorsForModals.ERROR_MSG_PHONE_IN_ASK_QUESTION, 'заполните это поле', 'Телефон'),
        (LocatorsForModals.ERROR_MSG_MESSAGE_IN_ASK_QUESTION, 'заполните это поле', 'Сообщение'),
        (LocatorsForModals.ERROR_MSG_CAPTCHA_IN_ASK_QUESTION, 'пройдите проверку', 'Капча'),
        (LocatorsForModals.ERROR_MSG_COFIDENTIONAL_IN_ASK_QUESTION, 'согласитесь с условиями', 'Чекбокс')
    ]
)
@pytest.mark.smoke
def test_check_errors_under_empty_fields_in_modal_ask_order(browser, open_card_order, locator, expected_error, field_name):
    """ Проверка ошибок под пустыми обязательными полями в модалке "Задать вопрос по заказу" """
    card_page = open_card_order  # Прокидываю фикстуру (3 в 1): Авторизация на сайте > Переход в ЛК: Заказы > Переход в карточку заказа
    modals = ModalsComponent(browser)  # Компонент модалки "Задать вопрос" (переиспользуется в разных разделах сайта)

    #    Открываю модалку "Задать вопрос по заказу" :
    (
        card_page.click_element(LocatorsForAccount.BTN_ASK_QUESTION_IN_ORDER_CARD)  # Кликаю кнопку "Задать вопрос по заказу"
        .wait_visible_element(LocatorsForModals.TITLE_IN_MODAL_ASK_QUESTION)  # Жду появления заголовка модалки
    )

    (
        modals.clear_field(LocatorsForModals.INPUT_NAME_IN_ASK_QUESTION)  # Очищаю поле "Ваше имя"
        .clear_field(LocatorsForModals.INPUT_PHONE_IN_ASK_QUESTION)  # Очищаю поле "Телефон"
        .clear_field(LocatorsForModals.INPUT_EMAIL_IN_ASK_QUESTION)  # Очищаю поле "E-Mail"
        .click_element(LocatorsForModals.BTN_SEND_IN_ASK_QUESTION)  # Кликаю по кнопке "Отправить"
        .wait_visible_element(locator)  # Жду появления ошибки под соответствующим полем
    )

    actual_error_msg = modals.check_text(locator).lower()
    assert expected_error in actual_error_msg, f'Под полем "{field_name}" ожидали ошибку: "{expected_error}", получили: "{actual_error_msg}"'


@allure.feature('Личный кабинет')
@allure.story('Таб "Заказы" > Карточка заказа > Модалка "Задать вопрос по заказу": Ошибки при вводе некорректных данных в поле "Телефон"')
@pytest.mark.parametrize(
    'incorrect_phone, expected_error_message', [
        ('929', 'номер слишком короткий'),
        ('12345678', 'неверный номер'),
        ('792394724722792394724722', 'номер слишком длинный')
    ]
)
@pytest.mark.smoke
def test_check_errors_under_phone_field_in_modal_ask_order(browser, open_card_order, incorrect_phone, expected_error_message):
    """ Проверка ошибок при вводе некорректных данных в поле "Телефон" """
    card_page = open_card_order  # Прокидываю фикстуру (3 в 1): Авторизация на сайте > Переход в ЛК: Заказы > Переход в карточку заказа
    modals = ModalsComponent(browser)  # Компонент модалки "Задать вопрос" (переиспользуется в разных разделах сайта)

    #    Открываю модалку "Задать вопрос по заказу" :
    (
        card_page.click_element(LocatorsForAccount.BTN_ASK_QUESTION_IN_ORDER_CARD)  # Кликаю кнопку "Задать вопрос по заказу"
        .wait_visible_element(LocatorsForModals.TITLE_IN_MODAL_ASK_QUESTION)  # Жду появления заголовка модалки
    )

    (
        modals.enter_text(LocatorsForModals.INPUT_PHONE_IN_ASK_QUESTION, incorrect_phone)  # Ввожу значение в поле "Телефон"
        .click_element(LocatorsForModals.BTN_SEND_IN_ASK_QUESTION)  # Кликаю по кнопке "Отправить"
        .wait_visible_element(LocatorsForModals.ERROR_MSG_PHONE_IN_ASK_QUESTION)  # Жду появление ошибки под полем "Телефон"
    )

    fact_error_msg = modals.check_text(LocatorsForModals.ERROR_MSG_PHONE_IN_ASK_QUESTION).lower()
    assert expected_error_message in fact_error_msg, f'Ожидали ошибку: "{expected_error_message}", получили: "{fact_error_msg}"'


@allure.feature('Личный кабинет')
@allure.story('Таб "Заказы" > Карточка заказа > Модалка "Задать вопрос по заказу": Ошибка "Неверный формат" при вводе некорректной почты')
@pytest.mark.parametrize(
    'email', [
        ('abcdgmail.com'),
        ('абвгд@mail.ru'),
        (' abcd@gmail.com'),
        ('abcd@gmail..com'),
        ('abcd@gmail@.com')
    ]
)
@pytest.mark.smoke
def test_check_error_under_email_field_in_modal_ask_order(browser, open_card_order, email):
    """ Проверка ошибки при вводе некорректных данных в поле "E-Mail" """
    card_page = open_card_order  # Прокидываю фикстуру (3 в 1): Авторизация на сайте > Переход в ЛК: Заказы > Переход в карточку заказа
    modals = ModalsComponent(browser)  # Компонент модалки "Задать вопрос" (переиспользуется в разных разделах сайта)

    #    Открываю модалку "Задать вопрос по заказу" :
    (
        card_page.click_element(LocatorsForAccount.BTN_ASK_QUESTION_IN_ORDER_CARD)  # Кликаю кнопку "Задать вопрос по заказу"
        .wait_visible_element(LocatorsForModals.TITLE_IN_MODAL_ASK_QUESTION)  # Жду появления заголовка модалки
    )

    (
        modals.enter_text(LocatorsForModals.INPUT_EMAIL_IN_ASK_QUESTION, email)  # Ввожу значение в поле "E-Mail"
        .press_enter(LocatorsForModals.INPUT_EMAIL_IN_ASK_QUESTION)  # Кликаю клавишу Enter (чтоб применить значение и получить ошибку)
        .wait_visible_element(LocatorsForModals.ERROR_MSG_EMAIL_IN_ASK_QUESTION)  # Жду появление ошибки под полем "E-Mail"
    )

    fact_err_msg = modals.check_text(LocatorsForModals.ERROR_MSG_EMAIL_IN_ASK_QUESTION).lower()
    assert "неверный формат" in fact_err_msg, f'Ожидали ошибку про "неверный формат", получили: {fact_err_msg}'
