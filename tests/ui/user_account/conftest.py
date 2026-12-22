import pytest

from config.settings import settings

from locators.catalog.listing_locators import LocatorsForListing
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

# ===============
# ЛИЧНЫЙ КАБИНЕТ :
# ===============
@pytest.fixture
def open_lk(browser, authorization):
    """
        Фикстура с шагами перехода в личный кабинет после успешной авторизации
    """
    lk = authorization  # Прокидываю фикстуру, в которой уже прописали корректную авторизацию

    browser.get(f'{settings.base_url}/personal/')  # Перехожу в ЛК

    lk.wait_visible_element(LocatorsForAccount.TITLE_IN_TAB)  # Жду прогрузки ЛК: когда появится заголовок

    return lk

# ==============================
# ЛИЧНЫЙ КАБИНЕТ > ТАБ "ЛИЧНЫЕ ДАННЫЕ" :
# ==============================
@pytest.fixture(scope='function')
def open_personal_data_tab(browser, authorization):
    """
        Фикстура с предварительными шагами:
        * Авторизоваться на сайте
        1. Перейти в ЛК: Таб "Личные данные"
    """
    personal_data_tab = AccountPage(authorization)

    browser.get(f'{settings.base_url}/personal/private/')  # Переходим на страницу таба "Личные данные"

    (
        personal_data_tab.wait_visible_element(LocatorsForAccount.TITLE_IN_TAB)  # Жду появления заголовка на странице таба
    )

    return AccountPage(authorization)

# =================================
# ЛИЧНЫЙ КАБИНЕТ > ТАБ "ИЗБРАННОЕ" :
# =================================
@pytest.fixture
def added_card_in_favorite(browser, authorization):
    """
        Фикстура с предварительными шагами:
        * Авторизоваться на сайте
        1. Перейти на страницу каталога
        2. Добавить карточку первого товара в избранное
        3. Подождать появления уведомления об успешности добавления товара
    """
    listing = ListingPage(authorization)

    browser.get(f'{settings.base_url}/catalog/rasprodazha/')  # Переходим на страницу каталога
    (
        listing.product_card.click_element(LocatorsForListing.BTN_ADDED_CARD_IN_FAVORITE)  # Добавляем в избранное первую карточку
        .wait_visible_element(LocatorsForListing.NOTICE_AFTER_ADDED_CARD)
    )

    return AccountPage(authorization)

# ==============================
# ЛИЧНЫЙ КАБИНЕТ > ТАБ "ПОМОЩЬ" :
# ==============================
@pytest.fixture(scope='function')
def open_help_tab(browser, authorization):
    """
        Фикстура с предварительными шагами:
        * Авторизоваться на сайте
        1. Перейти в ЛК: Таб "Помощь"
    """
    help_tab = AccountPage(authorization)

    browser.get(f'{settings.base_url}/help/faq/')  # Переходим на страницу таба "Помощь"

    (
        help_tab.wait_visible_element(LocatorsForAccount.TITLE_IN_TAB)  # Жду появления заголовка на странице таба
    )

    return AccountPage(authorization)

# ==============================
# ЛИЧНЫЙ КАБИНЕТ > ТАБ "ЗАКАЗЫ" :
# ==============================
@pytest.fixture(scope='function')
def open_orders_tab(browser, authorization):
    """
        Фикстура с предварительными шагами:
        * Авторизоваться на сайте
        1. Перейти в ЛК: Таб "Заказы"
    """
    help_tab = AccountPage(authorization)

    browser.get(f'{settings.base_url}/personal/orders/')  # Переходим на страницу таба "Заказы"

    help_tab.wait_visible_element(LocatorsForAccount.TITLE_IN_TAB)  # Жду появления заголовка на странице таба

    return AccountPage(authorization)

@pytest.fixture(scope='function')
def open_card_order(browser, authorization):
    """
        Фикстура с предварительными шагами:
        * Авторизоваться на сайте
        1. Перейти в ЛК: Таб "Заказы"
        2. Перейти в карточку заказа
    """
    card_page = AccountPage(authorization)

    browser.get(f'{settings.base_url}/personal/orders/')  # Переходим на страницу таба "Заказы"

    card_page.wait_visible_element(LocatorsForAccount.TITLE_IN_TAB)  # Жду появления заголовка на странице таба

    (
        card_page.click_element(LocatorsForAccount.ORDER_CARD)  # Кликаю_Перехожу в карточку заказа
        .wait_visible_element(LocatorsForAccount.TITLE_IN_TAB)  # Жду появления заголовка на странице
    )

    return AccountPage(authorization)
