import os
import pytest
import allure
from dotenv import load_dotenv

from config.settings import settings

from locators.components.header_locators import LocatorsForHeader
from locators.components.auth_locators import LocatorsForAuthModal

from pages.components.header import HeaderComponents
from pages.components.auth_modal import AuthModalComponent


load_dotenv()    # Функция, позволяющая читать файлы .env (по умолчанию Python не видит их) и добавлять все пары КЛЮЧ=ЗНАЧЕНИЕ в системные переменные окружения процесса


@allure.feature('Авторизация на сайте')
@allure.story('Проверить, что при вводе действительных данных происходит авторизация на сайте')
@pytest.mark.smoke
def test_correct_authorization(browser): # ✅
    """
        Проверить, что:
            при вводе действительных данных происходит авторизация на сайте:
                1. в правом верхнем углу страницы появляется уведомление об успешности авторизации
                ### 2. по клику кнопки "Войти" в хедере открывается страница личного кабинета == ОПИСАТЬ ЭТУ ПРОВЕРКУ, пока не реализовал
    """
    header = HeaderComponents(browser)
    auth_modal = AuthModalComponent(browser)
    true_login = os.getenv('TEST_USER_EMAIL', '')    # Прокидываю корректный логин из файла .env (в него скопипастил из .env.example): os.getenv() ищет все пары КЛЮЧ-ЗНАЧЕНИЕ
    true_password = os.getenv('TEST_USER_PASSWORD', '')    # Прокидываю корректный пароль из файла .env (в него скопипастил из .env.example): os.getenv() ищет все пары КЛЮЧ-ЗНАЧЕНИЕ

    browser.get(settings.base_url)  # Предусловие: перейти на главную страницу сайта
    header.click_element(LocatorsForHeader.LK_WIDGET_ICON)    # Нажимаю кнопку "Войти" в хедере
    auth_modal.wait_visible_element(LocatorsForAuthModal.MODAL_VHOD_V_LK)  # Жду появления на странице модалки "Вход в личный кабинет"

    assert "вход в личный кабинет" in auth_modal.check_text(LocatorsForAuthModal.TITLE_IN_AUTH_MODAL).lower(), f'Ожидали заголовок про "вход в личный кабинет", получили: "{auth_modal.check_text(LocatorsForAuthModal.TITLE_IN_AUTH_MODAL).lower()}"'

    (
        auth_modal.enter_text(LocatorsForAuthModal.INPUT_LOGIN, true_login)    # Ввожу корректный логин
        .enter_text(LocatorsForAuthModal.INPUT_PASSWORD, true_password)    # Ввожу корректный пароль
        .click_element(LocatorsForAuthModal.CHECKBOX_REMEMBER_ME)  # Кликаю по чекбоксу "Запомнить меня"
    )
    assert auth_modal.is_field_filled(LocatorsForAuthModal.INPUT_LOGIN), 'Поле "Логин" пустое'
    assert auth_modal.is_field_filled(LocatorsForAuthModal.INPUT_PASSWORD), 'Поле "Пароль" пустое'
    assert auth_modal.is_checkbox_checked(LocatorsForAuthModal.CHECKED_CHECKBOX_REMEMBER_ME), 'В чекбоксе "Запомнить меня" нет флажка'

    (
        auth_modal.click_element(LocatorsForAuthModal.BTN_LOGIN)  # Нажимаю кнопку "Войти"
        .wait_visible_element(LocatorsForAuthModal.NOTICE_AFTER_SUCCESS_AUTH)  # Жду появления на странице уведомления
    )
    assert auth_modal.is_visible_element(LocatorsForAuthModal.NOTICE_AFTER_SUCCESS_AUTH), 'Уведомление "Вы успешно авторизовались" не появилось'
    assert "вы успешно авторизовались" in auth_modal.check_text(LocatorsForAuthModal.NOTICE_AFTER_SUCCESS_AUTH).lower(), \
        f'Ожидали заголовок про "вы успешно авторизовались", получили: "{auth_modal.check_text(LocatorsForAuthModal.NOTICE_AFTER_SUCCESS_AUTH).lower()}"'

    #login_email = login; print(f'\nЛогин, указанный при авторизации: {login_email}')
    #title_notification_after_auth = auth_modal.check_title_notification_after_auth(); print(f'Заголовок уведомления: {title_notification_after_auth}')

    # assert auth_modal.is_visible_element(LocatorsForAuthModal.NOTICE_AFTER_SUCCESS_AUTH), 'Уведомление об успешной авторизации отсутствует'
    # assert auth_modal.check_title_notification_after_auth() != '', 'Заголовок в уведомлении отсутствует, либо пустой'
    # assert auth_modal.check_email_notification_after_auth() == true_login, 'Почта в уведомлении != логину, указанному при авторизации'


@allure.feature('Авторизация на сайте')
@allure.story('Проверить, что при авторизации с недействительными данными в модалке авторизации отображается уведомление: "Неверный логин или пароль."')
@pytest.mark.smoke
@pytest.mark.parametrize(
    'login, password', [
        ('itsamono@gmail.com', 'parol_808'),    # Корректный логин + Некорректный пароль
        ('itsamon@gmail.com', 'Parol_808'),    # Некорректный логин + Корректный пароль
        ('itsamon@gmail.com', 'parol_808')    # Некорректный логин + Некорректный пароль
    ]
)
def test_authorization_with_invalid_data(browser, login, password):
    """
        Проверить, что:
            при авторизации с недействительными данными в модалке авторизации отображается уведомление: "Неверный логин или пароль."
    """

    header = HeaderComponents(browser)
    auth_modal = AuthModalComponent(browser)

    (
        header.open_main_page()    # Предусловие: перейти на сам сайт
        .click_voity_button()    # Нажимаю кнопку "Войти" в хедере
    )

    (
        auth_modal.enter_login(login)    # Ввожу логин
        .enter_password(password)    # Ввожу пароль
        .click_auth_button()    # Нажимаю кнопку "Войти"
    )

    assert auth_modal.check_error_notification(), 'Уведомление о не успешности авторизации отсутствует'


@allure.feature('Авторизация на сайте')
@allure.story('Проверить, что авторизация недоступна, если обязательные поля не заполнены: под пустыми полями есть сообщение: "Заполните это поле!"')
@pytest.mark.smoke
def test_authorization_with_empty_required_fields(browser):
    """
        Проверить, что:
            авторизация недоступна, если обязательные поля не заполнены: под пустыми полями есть сообщение: "Заполните это поле!"
    """

    header = HeaderComponents(browser)
    auth_modal = AuthModalComponent(browser)

    (
        header.open_main_page()    # Предусловие: перейти на сам сайт
        .click_voity_button()    # Нажимаю кнопку "Войти" в хедере
    )

    auth_modal.click_auth_button()

    assert auth_modal.check_error_message_login(), 'Под полем "Логин" отсутствует сообщение об ошибке'
    assert auth_modal.check_error_message_password(), 'Под полем "Пароль" отсутствует сообщение об ошибке'
