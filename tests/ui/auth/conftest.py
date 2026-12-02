import pytest

from config.settings import settings

from locators.components.header_locators import LocatorsForHeader
from locators.components.auth_locators import LocatorsForAuthModal

from pages.components.header import HeaderComponents
from pages.components.auth_modal import AuthModalComponent


@pytest.fixture
def auth_modal_opened(browser):
    """ Фикстура для действия: Перейти на главную + Кликнуть на виджет "Войти" в хедере """

    header = HeaderComponents(browser)
    auth_modal = AuthModalComponent(browser)

    browser.get(settings.base_url)  # Предусловие: перейти на главную страницу сайта
    header.click_element(LocatorsForHeader.LK_WIDGET_ICON)  # Кликаю по виджету "Войти" в хедере
    auth_modal.wait_visible_element(LocatorsForAuthModal.MODAL_LOGIN)  # Жду появления на странице модалки "Вход в личный кабинет"
    return auth_modal
