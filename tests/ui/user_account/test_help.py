import pytest
import allure

from locators.user_account.account_locators import LocatorsForAccount
from locators.components.modals_locators import LocatorsForModals

from pages.components.modals import ModalsComponent


@allure.feature('Личный кабинет')
@allure.story('Таб "Помощь (Вопросы и ответы)": Базовые проверки страницы раздела')
@pytest.mark.smoke
def test_base_checks_help_tab_in_user_account(browser, open_help_tab):
    """ Базовые проверки таба "Помощь (Вопросы и ответы)" """
    help_tab = open_help_tab  # Прокидываю фикстуру (2 в 1), в которой уже прописали авторизацию с действительными данными + Переход в ЛК: Помощь

    assert "/help/faq/" in browser.current_url, 'Переход на страницу раздела "Вопросы и ответы" не произошел'
    assert help_tab.is_visible_element(LocatorsForAccount.BREADCRUMBS_IN_USER_ACCOUNT), 'Хлебных крошек на странице раздела "Вопросы и ответы" нет'
    assert "вопросы и ответы" in help_tab.check_text(LocatorsForAccount.TITLE_IN_TAB).lower(), \
        f'Ожидали заголовок про "вопросы и ответы", получили: {help_tab.check_text(LocatorsForAccount.TITLE_IN_TAB).lower()}'
    assert "ниже приведены реквизиты компании, в случае необходимости получения дополнительных документов:" in help_tab.check_text(LocatorsForAccount.DESCRIPTION_IN_HELP_TAB).lower(), \
        f'Ожидали описание с текстом "ниже приведены реквизиты компании, в случае необходимости получения дополнительных документов:", \
        получили: {help_tab.check_text(LocatorsForAccount.DESCRIPTION_IN_HELP_TAB).lower()}'
    assert help_tab.is_visible_element(LocatorsForAccount.TAB_QUESTION_DOST), 'Таба "Вопросы о доставке" на странице раздела "Вопросы и ответы" нет'
    assert help_tab.is_visible_element(LocatorsForAccount.TAB_QUESTION_VOZVR), 'Таба "Вопросы по возврату" на странице раздела "Вопросы и ответы" нет'
    assert help_tab.is_visible_element(LocatorsForAccount.TAB_QUESTION_OBSH), 'Таба "Общие вопросы" на странице раздела "Вопросы и ответы" нет'
    assert help_tab.is_visible_element(LocatorsForAccount.BLOCK_ASK_QUESTION), 'Блока "Задать вопрос" на странице раздела "Вопросы и ответы" нет'

    help_tab.click_element(LocatorsForAccount.DIV_SAMOVYVOZ)  # Кликаю по блоку: "Вопросы о доставке > Возможен ли самовывоз заказанного товара?"
    assert "самовывоз возможен с нашего склада по адресу" in help_tab.check_text(LocatorsForAccount.DETAILS_DIV_SAMOVYVOZ).lower(), \
        f'Ожидали описание с текстом "самовывоз возможен с нашего склада по адресу", получили: {help_tab.check_text(LocatorsForAccount.DETAILS_DIV_SAMOVYVOZ).lower()}'

    help_tab.click_element(LocatorsForAccount.DIV_DOSTAVKA)  # Кликаю по блоку: "Вопросы о доставке > Как осуществляется доставка по России?"
    assert "предусмотрено несколько вариантов доставки" in help_tab.check_text(LocatorsForAccount.DETAILS_DIV_DOSTAVKA).lower(), \
        f'Ожидали описание с текстом "предусмотрено несколько вариантов доставки", получили: {help_tab.check_text(LocatorsForAccount.DETAILS_DIV_DOSTAVKA).lower()}'

    help_tab.click_element(LocatorsForAccount.TAB_QUESTION_VOZVR)  # Переключаюсь на таб "Вопросы по возврату"
    help_tab.click_element(LocatorsForAccount.DIV_USL_VOZVRATA)  # Кликаю по блоку: "Вопросы по возврату > При каких условиях возможен возврат товара?"
    assert "вы можете вернуть товар, если" in help_tab.check_text(LocatorsForAccount.DETAILS_DIV_USL_VOZVRATA).lower(), \
        f'Ожидали описание с текстом "вы можете вернуть товар, если", получили: {help_tab.check_text(LocatorsForAccount.DETAILS_DIV_USL_VOZVRATA).lower()}'

    help_tab.click_element(LocatorsForAccount.DIV_VOZVRAT_TOVARA)  # Кликаю по блоку: "Вопросы по возврату > Какой товар подлежит возврату?"
    assert "товар подлежит возврату, если" in help_tab.check_text(LocatorsForAccount.DETAILS_DIV_VOZVRAT_TOVARA).lower(), \
        f'Ожидали описание с текстом "товар подлежит возврату, если", получили: {help_tab.check_text(LocatorsForAccount.DETAILS_DIV_VOZVRAT_TOVARA).lower()}'

    help_tab.click_element(LocatorsForAccount.TAB_QUESTION_OBSH)  # Переключаюсь на таб "Общие вопросы"
    help_tab.click_element(LocatorsForAccount.DIV_OPLATA_ZAKAZA)  # Кликаю по блоку: "Общие вопросы > Как можно оплатить заказ?"
    assert "мы предлагаем несколько удобных способов оплаты" in help_tab.check_text(LocatorsForAccount.DETAILS_DIV_OPLATA_ZAKAZA).lower(), \
        f'Ожидали описание с текстом "мы предлагаем несколько удобных способов оплаты", получили: {help_tab.check_text(LocatorsForAccount.DETAILS_DIV_OPLATA_ZAKAZA).lower()}'

    help_tab.click_element(LocatorsForAccount.DIV_OFORM_ZAKAZA)  # Кликаю по блоку: "Общие вопросы > Как оформить заказ?"
    assert "выберите товары и добавьте их в корзину" in help_tab.check_text(LocatorsForAccount.DETAILS_DIV_OFORM_ZAKAZA).lower(), \
        f'Ожидали описание с текстом "выберите товары и добавьте их в корзину", получили: {help_tab.check_text(LocatorsForAccount.DETAILS_DIV_OFORM_ZAKAZA).lower()}'


@allure.feature('Личный кабинет')
@allure.story('Таб "Помощь (Вопросы и ответы)": Базовые проверки модалки "Задать вопрос"')
@pytest.mark.smoke
def test_base_checks_modal_ask_question_in_help_tab(open_help_tab):
    """ Базовые проверки модалки "Задать вопрос" """
    help_tab = open_help_tab  # Прокидываю фикстуру (2 в 1), в которой уже прописали авторизацию с действительными данными + Переход в ЛК: Помощь

    (
        help_tab.click_element(LocatorsForAccount.BTN_WRITE_QUESTION)  # Кликаю кнопку "Задать вопрос"
        .wait_visible_element(LocatorsForModals.TITLE_IN_MODAL_ASK_QUESTION)  # Жду появления заголовка модалки
    )
    assert "задать вопрос" in help_tab.check_text(LocatorsForModals.TITLE_IN_MODAL_ASK_QUESTION).lower(), \
        f'Ожидали заголовок "задать вопрос", получили: {help_tab.check_text(LocatorsForModals.TITLE_IN_MODAL_ASK_QUESTION).lower()}'
    assert help_tab.is_visible_element(LocatorsForModals.MODAL_ASK_QUESTION), 'Модалка "Задать вопрос" не появилась на странице'
    assert help_tab.is_visible_element(LocatorsForModals.INPUT_NAME_IN_ASK_QUESTION), 'Поля "Ваше имя" в модалке "Задать вопрос" нет'
    assert help_tab.is_visible_element(LocatorsForModals.INPUT_PHONE_IN_ASK_QUESTION), 'Поля "Телефон" в модалке "Задать вопрос" нет'
    assert help_tab.is_visible_element(LocatorsForModals.INPUT_EMAIL_IN_ASK_QUESTION), 'Поля "E-Mail" в модалке "Задать вопрос" нет'
    assert help_tab.is_visible_element(LocatorsForModals.INPUT_INTERESTING_CARD_IN_ASK_QUESTION), 'Поля "Интересующий товар/услуга" в модалке "Задать вопрос" нет'
    assert help_tab.is_visible_element(LocatorsForModals.INPUT_MESSAGE_IN_ASK_QUESTION), 'Поля "Сообщение" в модалке "Задать вопрос" нет'
    assert help_tab.is_visible_element(LocatorsForModals.CHECKBOX_COFIDENTIONAL_IN_ASK_QUESTION), 'Чекбокса "Продолжая, вы соглашаетесь с..." в модалке "Задать вопрос" нет'
    assert help_tab.is_visible_element(LocatorsForModals.BTN_SEND_IN_ASK_QUESTION), 'Кнопки "Отправить" в модалке "Задать вопрос" нет'


@allure.feature('Личный кабинет')
@allure.story('Таб "Помощь (Вопросы и ответы)": Заполнение модалки "Задать вопрос"')
@pytest.mark.smoke
def test_enter_data_in_modal_ask_question_in_help_tab(browser, open_help_tab):
    """ Заполнение полей модалки "Задать вопрос" """
    help_tab = open_help_tab  # Прокидываю фикстуру (2 в 1), в которой уже прописали авторизацию с действительными данными + Переход в ЛК: Помощь
    modals = ModalsComponent(browser)  # Компонент модалки "Задать вопрос" (переиспользуется в разных разделах сайта)

    #    Открываю модалку "Задать вопрос" :
    (
        help_tab.click_element(LocatorsForAccount.BTN_WRITE_QUESTION)
        .wait_visible_element(LocatorsForModals.TITLE_IN_MODAL_ASK_QUESTION)
    )

    #    Заполняю поля модалки :
    (
        modals.clear_field(LocatorsForModals.INPUT_NAME_IN_ASK_QUESTION)  # Очищаю поле "Ваше имя"
        .clear_field(LocatorsForModals.INPUT_PHONE_IN_ASK_QUESTION)  # Очищаю поле "Телефон"
        .clear_field(LocatorsForModals.INPUT_EMAIL_IN_ASK_QUESTION)  # Очищаю поле "E-Mail"
        .enter_text(LocatorsForModals.INPUT_NAME_IN_ASK_QUESTION, 'test_name')  # Ввожу значение в поле "Ваше имя"
        .enter_text(LocatorsForModals.INPUT_PHONE_IN_ASK_QUESTION, '79295372391')  # Ввожу значение в поле "Телефон"
        .enter_text(LocatorsForModals.INPUT_EMAIL_IN_ASK_QUESTION, 'test_mail@mail.ru')  # Ввожу значение в поле "E-Mail"
        .enter_text(LocatorsForModals.INPUT_INTERESTING_CARD_IN_ASK_QUESTION, 'test_text')  # Ввожу значение в поле "Интересующий товар/услуга"
        .enter_text(LocatorsForModals.INPUT_MESSAGE_IN_ASK_QUESTION, 'test_message')  # Ввожу значение в поле "Сообщение"
        .click_element(LocatorsForModals.CHECKBOX_COFIDENTIONAL_IN_ASK_QUESTION)  # Кликаю по чекбоксу согласия
    )
    assert modals.is_field_filled(LocatorsForModals.INPUT_NAME_IN_ASK_QUESTION), 'В поле "Ваше имя" отсутствует значение'
    assert modals.is_field_filled(LocatorsForModals.INPUT_PHONE_IN_ASK_QUESTION), 'В поле "Телефон" отсутствует значение'
    assert modals.is_field_filled(LocatorsForModals.INPUT_EMAIL_IN_ASK_QUESTION), 'В поле "E-Mail" отсутствует значение'
    assert modals.is_field_filled(LocatorsForModals.INPUT_INTERESTING_CARD_IN_ASK_QUESTION), 'В поле "Интересующий товар/услуга" отсутствует значение'
    assert modals.is_field_filled(LocatorsForModals.INPUT_MESSAGE_IN_ASK_QUESTION), 'В поле "Сообщение" отсутствует значение'
    assert modals.is_checkbox_checked(LocatorsForModals.CHECKED_CHECKBOX_COFIDENTIONAL_IN_ASK_QUESTION), 'В чекбоксе согласия не появился флажок'


@allure.feature('Личный кабинет')
@allure.story('Таб "Помощь (Вопросы и ответы)": Ошибки под пустыми полями в модалке "Задать вопрос"')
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
def test_check_errors_under_empty_fields_in_modal_ask(browser, open_help_tab, locator, expected_error, field_name):
    """ Проверка ошибок под пустыми полями в модалке "Задать вопрос" """
    help_tab = open_help_tab  # Прокидываю фикстуру (2 в 1), в которой уже прописали авторизацию с действительными данными + Переход в ЛК: Помощь
    modals = ModalsComponent(browser)  # Компонент модалки "Задать вопрос" (переиспользуется в разных разделах сайта)

    #    Открываю модалку "Задать вопрос" :
    (
        help_tab.click_element(LocatorsForAccount.BTN_WRITE_QUESTION)
        .wait_visible_element(LocatorsForModals.TITLE_IN_MODAL_ASK_QUESTION)
    )

    (
        modals.clear_field(LocatorsForModals.INPUT_NAME_IN_ASK_QUESTION)  # Очищаю поле "Ваше имя"
        .clear_field(LocatorsForModals.INPUT_PHONE_IN_ASK_QUESTION)  # Очищаю поле "Телефон"
        .clear_field(LocatorsForModals.INPUT_EMAIL_IN_ASK_QUESTION)  # Очищаю поле "E-Mail"
        .click_element(LocatorsForModals.BTN_SEND_IN_ASK_QUESTION)  # Кликаю по кнопке "Отправить"
        .wait_visible_element(locator)  # Жду появления ошибки под соответствующим полем
    )

    actual_error_msg = modals.check_text(locator)
    assert expected_error in actual_error_msg.lower(), f'Под полем "{field_name}" ожидали ошибку: "{expected_error}", получили: "{actual_error_msg}"'


@allure.feature('Личный кабинет')
@allure.story('Таб "Помощь (Вопросы и ответы)": Ошибки при вводе некорректных данных в поле "Телефон"')
@pytest.mark.parametrize(
    'incorrect_phone, expected_error_message', [
        ('929', 'номер слишком короткий'),
        ('12345678', 'неверный номер'),
        ('792394724722792394724722', 'номер слишком длинный')
    ]
)
@pytest.mark.smoke
def test_check_errors_under_phone_field_in_modal_ask(browser, open_help_tab, incorrect_phone, expected_error_message):
    """ Проверка ошибок при вводе некорректных данных в поле "Телефон" """
    help_tab = open_help_tab  # Прокидываю фикстуру (2 в 1), в которой уже прописали авторизацию с действительными данными + Переход в ЛК: Помощь
    modals = ModalsComponent(browser)  # Компонент модалки "Задать вопрос" (переиспользуется в разных разделах сайта)

    #    Открываю модалку "Задать вопрос" :
    (
        help_tab.click_element(LocatorsForAccount.BTN_WRITE_QUESTION)
        .wait_visible_element(LocatorsForModals.TITLE_IN_MODAL_ASK_QUESTION)
    )

    (
        modals.enter_text(LocatorsForModals.INPUT_PHONE_IN_ASK_QUESTION, incorrect_phone)  # Ввожу значение в поле "Телефон"
        .click_element(LocatorsForModals.BTN_SEND_IN_ASK_QUESTION)  # Кликаю по кнопке "Отправить"
        .wait_visible_element(LocatorsForModals.ERROR_MSG_PHONE_IN_ASK_QUESTION)  # Жду появление ошибки под полем "Телефон"
    )

    fact_error_msg = modals.check_text(LocatorsForModals.ERROR_MSG_PHONE_IN_ASK_QUESTION)
    assert expected_error_message in fact_error_msg.lower(), f'Ожидали ошибку: "{expected_error_message}", получили: "{fact_error_msg}"'


@allure.feature('Личный кабинет')
@allure.story('Таб "Помощь (Вопросы и ответы)": Ошибка "Неверный формат" при вводе некорректной почты')
@pytest.mark.smoke
def test_check_error_under_email_field_in_modal_ask(browser, open_help_tab):
    """ Проверка ошибки при вводе некорректных данных в поле "E-Mail" """
    help_tab = open_help_tab  # Прокидываю фикстуру (2 в 1), в которой уже прописали авторизацию с действительными данными + Переход в ЛК: Помощь
    modals = ModalsComponent(browser)  # Компонент модалки "Задать вопрос" (переиспользуется в разных разделах сайта)

    #    Открываю модалку "Задать вопрос" :
    (
        help_tab.click_element(LocatorsForAccount.BTN_WRITE_QUESTION)
        .wait_visible_element(LocatorsForModals.TITLE_IN_MODAL_ASK_QUESTION)
    )

    (
        modals.enter_text(LocatorsForModals.INPUT_EMAIL_IN_ASK_QUESTION, 'incorrect_mail.com')  # Ввожу значение в поле "E-Mail"
        .press_enter(LocatorsForModals.INPUT_EMAIL_IN_ASK_QUESTION)  # Кликаю клавишу Enter (чтоб применить значение и получить ошибку)
        .wait_visible_element(LocatorsForModals.ERROR_MSG_EMAIL_IN_ASK_QUESTION)  # Жду появление ошибки под полем "E-Mail"
    )
    assert "неверный формат" in modals.check_text(LocatorsForModals.ERROR_MSG_EMAIL_IN_ASK_QUESTION).lower(), \
        f'Ожидали ошибку про "неверный формат", получили: {modals.check_text(LocatorsForModals.ERROR_MSG_EMAIL_IN_ASK_QUESTION).lower()}'
