import pytest
import allure

from locators.user_account.account_locators import LocatorsForAccount


@allure.feature('Личный кабинет')
@allure.story('Таб "Личные данные (Персональные данные)": Базовые проверки страницы раздела')
@pytest.mark.smoke
def test_base_checks_personal_data_tab_in_user_account(browser, open_personal_data_tab):
    """ Базовые проверки таба "Личные данные (Персональные данные)" """
    personal_data_tab = open_personal_data_tab  # Прокидываю фикстуру (2 в 1): Авторизация с действительными данными + Переход в ЛК: Личные данные (Персональные данные)

    assert "/personal/private/" in browser.current_url, 'Переход на страницу раздела "Личные данные (Персональные данные)" не произошел'
    assert personal_data_tab.is_visible_element(LocatorsForAccount.BREADCRUMBS_IN_USER_ACCOUNT), 'Хлебных крошек на странице раздела "Личные данные (Персональные данные)" нет'
    assert "персональные данные" in personal_data_tab.check_text(LocatorsForAccount.TITLE_IN_TAB).lower(), \
        f'Ожидали заголовок про "персональные данные", получили: {personal_data_tab.check_text(LocatorsForAccount.TITLE_IN_TAB).lower()}'
    assert "контактные данные" in personal_data_tab.check_text(LocatorsForAccount.TITLE_IN_CONTACT_BLOCK).lower(), \
        f'Ожидали заголовок про "контактные данные", получили: {personal_data_tab.check_text(LocatorsForAccount.TITLE_IN_CONTACT_BLOCK).lower()}'
    assert personal_data_tab.is_visible_element(LocatorsForAccount.INPUT_NAME_IN_TAB_PERSONAL_DATA), 'Поля "Фамилия Имя Отчество" на странице раздела "Личные данные (Персональные данные)" нет'
    assert personal_data_tab.is_visible_element(LocatorsForAccount.INPUT_EMAIL_IN_TAB_PERSONAL_DATA), 'Поля "E-mail" на странице раздела "Личные данные (Персональные данные)" нет'
    assert personal_data_tab.is_visible_element(LocatorsForAccount.INPUT_PHONE_IN_TAB_PERSONAL_DATA), 'Поля "Телефон" на странице раздела "Личные данные (Персональные данные)" нет'
    assert personal_data_tab.is_visible_element(LocatorsForAccount.BTN_SAVE_IN_TAB_PERSONAL_DATA), 'Кнопки "Сохранить изменения" на странице раздела "Личные данные (Персональные данные)" нет'


@allure.feature('Личный кабинет')
@allure.story('Таб "Личные данные (Персональные данные)": Успешное изменение данных')
@pytest.mark.smoke
def test_success_update_data(open_personal_data_tab):
    """ Успешное изменение данных """
    personal_data_tab = open_personal_data_tab  # Прокидываю фикстуру (2 в 1): Авторизация с действительными данными + Переход в ЛК: Личные данные (Персональные данные)
    new_fio = 'newFio'
    new_email = 'itsamono@gmail.com'
    new_phone = '79294010203'

    (
        personal_data_tab.clear_field(LocatorsForAccount.INPUT_NAME_IN_TAB_PERSONAL_DATA)  # Очищаю поле "ФИО"
        .clear_field(LocatorsForAccount.INPUT_EMAIL_IN_TAB_PERSONAL_DATA)  # Очищаю поле "E-Mail"
        .clear_field(LocatorsForAccount.INPUT_PHONE_IN_TAB_PERSONAL_DATA)  # Очищаю поле "Телефон"
        .enter_text(LocatorsForAccount.INPUT_NAME_IN_TAB_PERSONAL_DATA, new_fio)  # Заполняю поле "ФИО"
        .enter_text(LocatorsForAccount.INPUT_EMAIL_IN_TAB_PERSONAL_DATA, new_email)  # Заполняю поле "E-Mail"
        .enter_text(LocatorsForAccount.INPUT_PHONE_IN_TAB_PERSONAL_DATA, new_phone)  # Заполняю поле "Телефон"
        .click_element(LocatorsForAccount.BTN_SAVE_IN_TAB_PERSONAL_DATA)  # Кликаю по кнопке "Сохранить изменения"
        .wait_visible_element(LocatorsForAccount.MSG_AFTER_SAVING_NEW_DATA)  # Жду появления уведомления об успешности изменения данных
    )


    assert 'изменения сохранены' in personal_data_tab.check_text(LocatorsForAccount.MSG_AFTER_SAVING_NEW_DATA).lower(), \
        f'Ожидали уведомление про "изменения сохранены", получили: "{personal_data_tab.check_text(LocatorsForAccount.MSG_AFTER_SAVING_NEW_DATA).lower()}"'
    assert personal_data_tab.get_element_value(LocatorsForAccount.INPUT_NAME_IN_TAB_PERSONAL_DATA, 'value') == new_fio, \
        f'ФИО не сохранился: ожидали = "{new_fio}", получили = "{personal_data_tab.get_attribute(LocatorsForAccount.INPUT_NAME_IN_TAB_PERSONAL_DATA, 'value')}"'
    assert personal_data_tab.get_element_value(LocatorsForAccount.INPUT_EMAIL_IN_TAB_PERSONAL_DATA, 'value') == new_email, \
        f'E-mail не сохранился: ожидали = "{new_email}", получили = "{personal_data_tab.get_attribute(LocatorsForAccount.INPUT_EMAIL_IN_TAB_PERSONAL_DATA, 'value')}"'
    assert '(929) 401-02-03' in personal_data_tab.get_element_value(LocatorsForAccount.INPUT_PHONE_IN_TAB_PERSONAL_DATA), \
        f'Ожидали номер с "(929) 401-02-03", получили: "{personal_data_tab.get_element_value(LocatorsForAccount.INPUT_PHONE_IN_TAB_PERSONAL_DATA)}"'



@allure.feature('Личный кабинет')
@allure.story('Таб "Личные данные (Персональные данные)": Валидация обязательных полей')
@pytest.mark.parametrize(
    'locator, expected_error', [
        (LocatorsForAccount.ERROR_INPUT_NAME_IN_TAB_PERSONAL_DATA, 'this field is required'),
        (LocatorsForAccount.ERROR_INPUT_EMAIL_IN_TAB_PERSONAL_DATA, 'this field is required'),
        (LocatorsForAccount.ERROR_INPUT_PHONE_IN_TAB_PERSONAL_DATA, 'this field is required')
    ]
)
@pytest.mark.smoke
def test_check_errors_under_req_fields(open_personal_data_tab, locator, expected_error):
    """Проверить, что под пустыми обязательными полями "ФИО, E-mail, Телефон" есть ошибки"""
    personal_data_tab = open_personal_data_tab  # Прокидываю фикстуру (2 в 1): Авторизация с действительными данными + Переход в ЛК: Личные данные (Персональные данные)

    #    Предусловие: Удалить значения в полях "ФИО, E-mail, Телефон" (сейчас они по умолчанию предзаполнены)
    (
        personal_data_tab.clear_field(LocatorsForAccount.INPUT_NAME_IN_TAB_PERSONAL_DATA)  # Очищаю поле "ФИО"
        .clear_field(LocatorsForAccount.INPUT_EMAIL_IN_TAB_PERSONAL_DATA)  # Очищаю поле "E-Mail"
        .clear_field(LocatorsForAccount.INPUT_PHONE_IN_TAB_PERSONAL_DATA)  # Очищаю поле "Телефон"
        .click_element(LocatorsForAccount.BTN_SAVE_IN_TAB_PERSONAL_DATA)  # Кликаю по кнопке "Сохранить изменения"
        .wait_visible_element(locator)  # Жду появления ошибки под полями
    )

    error_msg = personal_data_tab.check_text(locator)
    assert expected_error in error_msg.lower(), f'Ожидаемый текст ошибки: "{expected_error}", получили: "{error_msg}"'


@allure.feature('Личный кабинет')
@allure.story('Таб "Личные данные (Персональные данные)": Валидация обязательных полей')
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
def test_check_errors_email(open_personal_data_tab, email):
    """ Проверить, что при вводе некорректной почты под полем "E-mail" отображается ошибка: "Please enter a valid email address" """
    personal_data_tab = open_personal_data_tab  # Прокидываю фикстуру (2 в 1): Авторизация с действительными данными + Переход в ЛК: Личные данные (Персональные данные)

    (
        personal_data_tab.clear_field(LocatorsForAccount.INPUT_EMAIL_IN_TAB_PERSONAL_DATA)
        .enter_text(LocatorsForAccount.INPUT_EMAIL_IN_TAB_PERSONAL_DATA, email)
        .click_element(LocatorsForAccount.BTN_SAVE_IN_TAB_PERSONAL_DATA)  # Кликаю по кнопке "Сохранить изменения"
        .wait_visible_element(LocatorsForAccount.ERROR_INPUT_EMAIL_IN_TAB_PERSONAL_DATA)  # Жду появления ошибки под полем "E-mail"
    )

    assert "please enter a valid email address" in personal_data_tab.check_text(LocatorsForAccount.ERROR_INPUT_EMAIL_IN_TAB_PERSONAL_DATA).lower(), \
        f'Ожидали ошибку про "please enter a valid email address", получили: {personal_data_tab.check_text(LocatorsForAccount.ERROR_INPUT_EMAIL_IN_TAB_PERSONAL_DATA).lower()}'


@allure.feature('Личный кабинет')
@allure.story('Таб "Личные данные (Персональные данные)": Валидация обязательных полей')
@pytest.mark.smoke
def test_check_error_notice(open_personal_data_tab):
    """ Проверить, что после сохранения изменений с некорректной почтой появляется уведомление с ошибкой: "Неверный email!" """
    personal_data_tab = open_personal_data_tab  # Прокидываю фикстуру (2 в 1): Авторизация с действительными данными + Переход в ЛК: Личные данные (Персональные данные)

    (
        personal_data_tab.clear_field(LocatorsForAccount.INPUT_EMAIL_IN_TAB_PERSONAL_DATA)
        .enter_text(LocatorsForAccount.INPUT_EMAIL_IN_TAB_PERSONAL_DATA, 'itsamono@gmailcom')
        .click_element(LocatorsForAccount.BTN_SAVE_IN_TAB_PERSONAL_DATA)  # Кликаю по кнопке "Сохранить изменения"
        .wait_visible_element(LocatorsForAccount.NOTICE_WITH_ERROR)  # Жду появления уведомления с ошибкой
    )

    assert "неверный email" in personal_data_tab.check_text(LocatorsForAccount.NOTICE_WITH_ERROR).lower(), \
        f'Ожидали уведомление про "неверный email", получили: {personal_data_tab.check_text(LocatorsForAccount.NOTICE_WITH_ERROR).lower()}'
