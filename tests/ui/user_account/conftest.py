import pytest

from config.settings import settings

from locators.user_account.account_locators import LocatorsForAccount
from locators.components.auth_locators import LocatorsForAuthModal
from locators.components.header_locators import LocatorsForHeader

from pages.components.header import HeaderComponents
from pages.components.auth_modal import AuthModalComponent
from pages.user_account.account_page import AccountPage
from pages.catalog.listing_page import ListingPage


@pytest.fixture
def authorization(browser):
    """ Фикстура, возвращающая драйвер, в котором пользователь уже авторизован (авторизация с действительными данными) """
    header = HeaderComponents(browser)
    auth = AuthModalComponent(browser)
    email = settings.test_user_email
    password = settings.test_user_password

    browser.get(settings.base_url)

    header.click_element(LocatorsForHeader.LK_WIDGET_ICON)  # Кликаю виджет "Войти" в хедере
    (
        auth.enter_text(LocatorsForAuthModal.INPUT_LOGIN, email)
        .enter_text(LocatorsForAuthModal.INPUT_PASSWORD, password)
        .click_element(LocatorsForAuthModal.BTN_LOGIN)  # Кликаю кнопку "Войти"
        .wait_visible_element(LocatorsForAuthModal.NOTICE_AFTER_SUCCESS_AUTH)  # Жду появления уведомления об успешности авторизации
    )

    yield browser  # Отдаем драйвер в тест


@pytest.fixture
def open_lk(browser, authorization):
    """
        Фикстура с шагами перехода в личный кабинет после успешной авторизации
    """
    account = AccountPage(authorization)  # Прокидываю фикстуру, в которой уже прописали корректную авторизацию

    browser.get(f'{settings.base_url}/personal/')  # Перехожу в ЛК

    account.wait_visible_element(LocatorsForAccount.TITLE_IN_TAB)  # Жду прогрузки ЛК: когда появится заголовок

    return account


# @pytest.fixture
# def account_with_favorite_item(open_lk, authorization):
#     """
#     Фикстура-предусловие для тестов раздела "Избранное" в ЛК.
#
#     Зависимости (цепочка):
#         authorization → авторизует пользователя
#         open_lk       → открывает ЛК (зависит от authorization)
#
#     Логика фикстуры:
#         1. Пользователь уже авторизован и находится в ЛК (через open_lk)
#         2. Уходим в каталог и добавляем первый товар в избранное
#         3. Возвращаемся в ЛК на вкладку "Избранные товары"
#
#     Возвращает: AccountPage, готовый к действию (клик "Очистить" и т.п.)
#     """
#     # open_lk уже вернул AccountPage, у которого есть .driver
#     listing = ListingPage(open_lk.driver)
#
#     # Добавляем товар в избранное из каталога
#     (
#         listing.open_page_category_with_sorting_filters()
#         .product_card.click_button_add_cart_in_favorite()
#     )
#
#     # Возвращаемся в ЛК и переходим на вкладку "Избранные"
#     (
#         open_lk.open_account_page()
#         .click_tab_favorite_cards()
#     )
#
#     return open_lk