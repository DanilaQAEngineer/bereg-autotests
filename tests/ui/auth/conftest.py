import pytest

from config.settings import settings

from locators.components.header_locators import LocatorsForHeader
from locators.components.auth_locators import LocatorsForAuthModal

from pages.components.header import HeaderComponents
from pages.components.auth_modal import AuthModalComponent
from pages.auth.register_page import RegisterPage


@pytest.fixture
def auth_modal_opened(browser):
    """
        Фикстура с предварительными шагами до начала тестирования авторизации:
            Перейти на главную > Кликнуть на виджет "Войти/ЛК" > Подождать появления модалки
    """
    header = HeaderComponents(browser)
    auth_modal = AuthModalComponent(browser)
    browser.get(settings.base_url)  # Перехожу на главную

    header.click_element(LocatorsForHeader.LK_WIDGET_ICON)  # Кликаю на виджет ЛК в хедере

    auth_modal.wait_visible_element(LocatorsForAuthModal.MODAL_LOGIN)  # Жду появления модалки на странице

    return auth_modal


@pytest.fixture
def registration_page_opened(browser):
    """
        Фикстура с предварительными шагами до начала тестирования регистрации:
            Перейти на главную > Кликнуть на виджет "Войти/ЛК" > Подождать появления модалки > Кликнуть "Зарегистрироваться" > Подождать полной загрузки страницы с формой регистрации
    """
    header = HeaderComponents(browser)
    auth_modal = AuthModalComponent(browser)
    registration = RegisterPage(browser)
    browser.get(settings.base_url)  # Перехожу на главную

    header.click_element(LocatorsForHeader.LK_WIDGET_ICON)  # Кликаю на виджет ЛК в хедере

    auth_modal.wait_visible_element(LocatorsForAuthModal.MODAL_LOGIN)  # Жду появления модалки на странице
    auth_modal.click_element(LocatorsForAuthModal.BTN_REGISTRATION)  # В модалке "Вход в личный кабинет" жму кнопку "Регистрация"

    registration.wait_visible_element(LocatorsForAuthModal.BTN_REGISTRATION_IN_REGISTRATION_PAGE)  # Жду полной загрузки страницы: когда на ней появится кнопка "Зарегистрироваться"
    registration.click_element(LocatorsForAuthModal.CHECKBOX_2_IN_REGISTRATION_PAGE)  # Снимаю чекбокс у второго поля (шаг нужен для полной очистки формы "Регистрация")

    return registration
