import os
import pytest
import allure

from config.settings import settings

from locators.components.header_locators import LocatorsForHeader
from locators.components.auth_locators import LocatorsForAuthModal

from pages.components.header import HeaderComponents
from pages.components.auth_modal import AuthModalComponent


@allure.feature('Авторизация на сайте') # ✅
@allure.story('Проверить наличие всех обязательных элементов модалки "Вход в личный кабинет"')
@pytest.mark.smoke
def test_check_all_elements_auth_modal(browser):
    """
        Проверить, что в модалке "Вход в личный кабинет" есть: Заголовок, Инпуты, Чекбоксы, Кнопки
    """
    header = HeaderComponents(browser)
    auth_modal = AuthModalComponent(browser)

    browser.get(settings.base_url)  # Предусловие: перейти на главную страницу сайта
    header.click_element(LocatorsForHeader.LK_WIDGET_ICON)  # Кликаю по виджету "Войти" в хедере
    auth_modal.wait_visible_element(LocatorsForAuthModal.MODAL_LOGIN)  # Жду появления на странице модалки "Вход в личный кабинет"

    assert auth_modal.is_visible_element(LocatorsForAuthModal.MODAL_LOGIN), 'Модалка "Вход в личный кабинет" не появилась на странице'
    assert "вход в личный кабинет" in auth_modal.check_text(LocatorsForAuthModal.TITLE_IN_AUTH_MODAL).lower(), f'Ожидали заголовок про "вход в личный кабинет", получили: "{auth_modal.check_text(LocatorsForAuthModal.TITLE_IN_AUTH_MODAL).lower()}"'
    assert auth_modal.is_visible_element(LocatorsForAuthModal.INPUT_LOGIN), 'Поле "Логин" отсутствует'
    assert auth_modal.is_visible_element(LocatorsForAuthModal.INPUT_PASSWORD), 'Поле "Пароль" отсутствует'
    assert auth_modal.is_visible_element(LocatorsForAuthModal.CHECKBOX_REMEMBER_ME), 'Чекбокс "Запомнить меня" отсутствует'
    assert auth_modal.is_visible_element(LocatorsForAuthModal.FARGOT_PASSWORD), 'Гиперссылка "Забыли пароль?" отсутствует'
    assert auth_modal.is_visible_element(LocatorsForAuthModal.BTN_LOGIN), 'Кнопка "Войти" отсутствует'
    assert auth_modal.is_visible_element(LocatorsForAuthModal.BTN_REGISTRATION), 'Кнопка "Регистрация" отсутствует'


@allure.feature('Авторизация на сайте') # ✅
@allure.story('Проверить, что при вводе действительных данных происходит авторизация на сайте')
@pytest.mark.smoke
def test_correct_authorization(browser):
    """
        Проверить, что:
            при вводе действительных данных происходит авторизация на сайте:
                1. в правом верхнем углу страницы появляется уведомление об успешности авторизации
                2. по клику кнопки "Войти" в хедере открывается страница личного кабинета == ОПИСАТЬ ЭТУ ПРОВЕРКУ, пока не реализовал
    """
    header = HeaderComponents(browser)
    auth_modal = AuthModalComponent(browser)
    true_login = settings.test_user_email  # Прокидываю корректный логин из файлов settings + env
    true_password = settings.test_user_password  # Прокидываю корректный пароль из файлов settings + env

    browser.get(settings.base_url)  # Предусловие: перейти на главную страницу сайта
    header.click_element(LocatorsForHeader.LK_WIDGET_ICON)    # Кликаю по виджету "Войти" в хедере
    auth_modal.wait_visible_element(LocatorsForAuthModal.MODAL_LOGIN)  # Жду появления на странице модалки "Вход в личный кабинет"

    (
        auth_modal.enter_text(LocatorsForAuthModal.INPUT_LOGIN, true_login)    # Ввожу действительный логин
        .enter_text(LocatorsForAuthModal.INPUT_PASSWORD, true_password)    # Ввожу действительный пароль
        .click_element(LocatorsForAuthModal.CHECKBOX_REMEMBER_ME)  # Кликаю по чекбоксу "Запомнить меня"
    )
    assert auth_modal.is_field_filled(LocatorsForAuthModal.INPUT_LOGIN), 'Поле "Логин" пустое'
    assert auth_modal.is_field_filled(LocatorsForAuthModal.INPUT_PASSWORD), 'Поле "Пароль" пустое'
    assert auth_modal.is_checkbox_checked(LocatorsForAuthModal.CHECKED_CHECKBOX_REMEMBER_ME), 'В чекбоксе "Запомнить меня" нет флажка'

    (
        auth_modal.click_element(LocatorsForAuthModal.BTN_LOGIN)  # Кликаю кнопку "Войти"
        .wait_visible_element(LocatorsForAuthModal.NOTICE_AFTER_SUCCESS_AUTH)  # Жду появления на странице уведомления
    )
    assert auth_modal.is_visible_element(LocatorsForAuthModal.NOTICE_AFTER_SUCCESS_AUTH), 'Уведомление "Вы успешно авторизовались" не появилось'
    assert "вы успешно авторизовались" in auth_modal.check_text(LocatorsForAuthModal.NOTICE_AFTER_SUCCESS_AUTH).lower(), f'Ожидали заголовок про "вы успешно авторизовались", получили: "{auth_modal.check_text(LocatorsForAuthModal.NOTICE_AFTER_SUCCESS_AUTH).lower()}"'

    header.click_element(LocatorsForHeader.LK_WIDGET_ICON)  # Повторно Кликаю по виджету "Войти" в хедере, чтобы убедиться, что по клику "Войти" теперь открывается ЛК
    assert "/personal/" in browser.current_url, 'Ссылка не изменилась: после авторизации по клику кнопки "Войти" не открывается ЛК'

@allure.feature('Авторизация на сайте') # ✅
@allure.story('Проверить, что при авторизации с недействительными данными в модалке авторизации отображается уведомление: "Неверный логин или пароль."')
@pytest.mark.smoke
@pytest.mark.parametrize(
    'login, password', [
        # ('itsamono@gmail.com', 'parol_808'),  # Корректный логин + Некорректный пароль
        # ('itsamon@gmail.com', 'Parol_808'),  # Некорректный логин + Корректный пароль
        ('Itsamono@gmail.com', 'parol_808')  # Некорректный логин + Некорректный пароль
    ]
)
def test_authorization_with_invalid_data(browser, login, password):
    """
        Проверить, что:
            при авторизации с недействительными данными в модалке авторизации отображается уведомление: "Неверный логин или пароль."
    """

    header = HeaderComponents(browser)
    auth_modal = AuthModalComponent(browser)

    browser.get(settings.base_url)  # Предусловие: перейти на главную страницу сайта
    header.click_element(LocatorsForHeader.LK_WIDGET_ICON)  # Кликаю по виджету "Войти" в хедере
    auth_modal.wait_visible_element(LocatorsForAuthModal.MODAL_LOGIN)  # Жду появления на странице модалки "Вход в личный кабинет"

    (
        auth_modal.enter_text(LocatorsForAuthModal.INPUT_LOGIN, login)  # Ввожу НЕдействительный логин
        .enter_text(LocatorsForAuthModal.INPUT_PASSWORD, password)  # Ввожу НЕдействительный пароль
        .click_element(LocatorsForAuthModal.BTN_LOGIN)    # Нажимаю кнопку "Войти"
        .wait_visible_element(LocatorsForAuthModal.ERROR_NOTIFICATION)  # Жду появления уведомления об ошибке
    )

    assert auth_modal.is_visible_element(LocatorsForAuthModal.ERROR_NOTIFICATION), 'Уведомление о не успешности авторизации отсутствует'
    assert "неверный логин или пароль" in auth_modal.check_text(LocatorsForAuthModal.ERROR_NOTIFICATION).lower(), f'Ожидали ошибку про "неверный логин или пароль", получили: "{auth_modal.check_text(LocatorsForAuthModal.ERROR_NOTIFICATION).lower()}"'


@allure.feature('Авторизация на сайте') # ✅
@allure.story('Проверить, что авторизация недоступна, если обязательные поля не заполнены: под пустыми полями есть сообщение: "Заполните это поле!"')
@pytest.mark.smoke
def test_check_errors_under_empty_required_fields(browser):
    """
        Проверить, что:
            авторизация недоступна, если обязательные поля не заполнены: под пустыми полями есть сообщение: "Заполните это поле!"
    """

    header = HeaderComponents(browser)
    auth_modal = AuthModalComponent(browser)

    browser.get(settings.base_url)  # Предусловие: перейти на главную страницу сайта
    header.click_element(LocatorsForHeader.LK_WIDGET_ICON)  # Кликаю по виджету "Войти" в хедере
    auth_modal.wait_visible_element(LocatorsForAuthModal.MODAL_LOGIN)  # Жду появления на странице модалки "Вход в личный кабинет"

    (
        auth_modal.click_element(LocatorsForAuthModal.BTN_LOGIN)  # Нажимаю кнопку "Войти"
        .wait_visible_element(LocatorsForAuthModal.ERROR_MSG_PASSWORD)  # Жду появления ошибок под пустым полем "Пароль"
    )
    assert "заполните это поле" in auth_modal.check_text(LocatorsForAuthModal.ERROR_MSG_LOGIN).lower(), f'Ожидали сообщение про "заполните это поле", получили: "{auth_modal.check_text(LocatorsForAuthModal.ERROR_MSG_LOGIN).lower()}"'
    assert "заполните это поле" in auth_modal.check_text(LocatorsForAuthModal.ERROR_MSG_PASSWORD).lower(), f'Ожидали сообщение про "заполните это поле", получили: "{auth_modal.check_text(LocatorsForAuthModal.ERROR_MSG_PASSWORD).lower()}"'
