import allure
import pytest

from locators.components.footer_locators import LocatorsForFooterMenu


@allure.feature('Подписка в футер-меню')
@allure.story('Проверить наличие в футере формы подписки на рассылку')
@pytest.mark.smoke
def test_check_subscribes_in_footer(scroll_subscribe_in_footer):
    """ Тест проверяет, что в футере есть форма подписки на рассылку """
    footer = scroll_subscribe_in_footer  # Фикстура с предварительными шагами: Перейти на главную > Пролистать до блока подписки в футере

    assert footer.is_visible_element(LocatorsForFooterMenu.TITLE_SUBSCRIBES_IN_FOOTER), 'Заголовка "Подписаться на новости и акции" в футере нет'
    assert "подписаться" in footer.check_text(LocatorsForFooterMenu.TITLE_SUBSCRIBES_IN_FOOTER).lower(), \
        f'Ожидали заголовок про "подписаться...", получили: "{footer.check_text(LocatorsForFooterMenu.TITLE_SUBSCRIBES_IN_FOOTER).lower()}"'
    assert footer.is_visible_element(LocatorsForFooterMenu.INPUT_EMAIL_IN_FOOTER), 'Поля ввода почты в футере нет'
    assert footer.is_visible_element(LocatorsForFooterMenu.BTN_SUBSCRIBES_IN_FOOTER), 'Кнопки "Подписаться" в футере нет'


@allure.feature('Подписка в футер-меню')
@allure.story('Ввод почты в поле E-mail в футере')
@pytest.mark.smoke
def test_enter_email_for_subscribes_in_footer(scroll_subscribe_in_footer):
    """ Тест проверяет, что в поле с почтой в футере доступен ввод данных """
    footer = scroll_subscribe_in_footer  # Фикстура с предварительными шагами: Перейти на главную > Пролистать до блока подписки в футере

    footer.enter_text(LocatorsForFooterMenu.INPUT_EMAIL_IN_FOOTER, 'itsamono@gmail.com')

    assert footer.is_field_filled(LocatorsForFooterMenu.INPUT_EMAIL_IN_FOOTER), 'Поле с почтой пустое'


@allure.feature('Модалка подписки на рассылку в футере')
@allure.story('Открытие модалки "Подписка на рассылку"')
@pytest.mark.smoke
def test_open_modal_subscribes(scroll_subscribe_in_footer):
    """ Тест проверяет, что по клику кнопки "Подписаться" открывается модалка подписки на рассылку """
    footer = scroll_subscribe_in_footer  # Фикстура с предварительными шагами: Перейти на главную > Пролистать до блока подписки в футере

    (
        footer.click_element(LocatorsForFooterMenu.BTN_SUBSCRIBES_IN_FOOTER)
        .wait_visible_element(LocatorsForFooterMenu.MODAL_SUBSCRIBES)  # Жду появления на странице модалки "Подписка на рассылку"
    )

    assert footer.is_visible_element(LocatorsForFooterMenu.TITLE_IN_MODAL_SUBSCRIBES), 'Модалка подписки на рассылку не открылась'
    assert "подписка на рассылку" in footer.check_text(LocatorsForFooterMenu.TITLE_IN_MODAL_SUBSCRIBES).lower(), \
        f'Ожидали заголовок про "подписка на рассылку", получили: "{footer.check_text(LocatorsForFooterMenu.TITLE_IN_MODAL_SUBSCRIBES).lower()}"'
    assert footer.is_visible(LocatorsForFooterMenu.INPUT_EMAIL_IN_MODAL_SUBSCRIBES), 'Поле с почтой в модалке подписки отсутствует'
    assert footer.is_visible(LocatorsForFooterMenu.CHECKBOX_IN_MODAL_SUBSCRIBES), 'Чекбокс согласия с политикой сайта в модалке подписки отсутствует'
    assert footer.is_visible(LocatorsForFooterMenu.BTN_SUBSCRIBES_IN_MODAL_SUBSCRIBES), 'Кнопка "Подписаться" в модалке подписки отсутствует'
    assert footer.is_visible(LocatorsForFooterMenu.BTN_CLOSE_MODAL_SUBSCRIBES), 'Кнопка закрытия модалки в модалке подписки отсутствует'


@allure.feature('Модалка подписки на рассылку в футере')
@allure.story('Закрытие модалки "Подписка на рассылку"')
@pytest.mark.smoke
def test_close_modal_subscribes(scroll_subscribe_in_footer):
    """ Тест проверяет, что по клику кнопки "Х" модалка подписки на рассылку закрывается """
    footer = scroll_subscribe_in_footer  # Фикстура с предварительными шагами: Перейти на главную > Пролистать до блока подписки в футере

    (
        footer.click_element(LocatorsForFooterMenu.BTN_SUBSCRIBES_IN_FOOTER)
        .wait_visible_element(LocatorsForFooterMenu.MODAL_SUBSCRIBES)  # Жду появления на странице модалки "Подписка на рассылку"
        .click_element(LocatorsForFooterMenu.BTN_CLOSE_MODAL_SUBSCRIBES)
    )

    assert footer.wait_until_invisible(LocatorsForFooterMenu.MODAL_SUBSCRIBES), 'Модалка подписки на рассылку не закрылась'


@allure.feature('Модалка подписки на рассылку в футере')
@allure.story('Проверить, что доступно заполнение полей модалки "Подписка на рассылку"')
@pytest.mark.smoke
def test_enter_data_modal_subscribes(open_subscribe_modal_in_footer):
    """ Тест проверяет, что в инпут-поля модалки "Подписка на рассылку" доступен ввод значений + Чекбоксы меняют состояние по клику """
    footer = open_subscribe_modal_in_footer  # Фикстура с предварительными шагами: Перейти на главную > Пролистать до блока подписки в футере + Клик по кнопке "Подписаться" в футере (открытие модалки "Подписка на рассылку")

    (
        footer.enter_text(LocatorsForFooterMenu.INPUT_EMAIL_IN_MODAL_SUBSCRIBES, 'itsamono@gmail.com')
        .click_element(LocatorsForFooterMenu.CHECKBOX_IN_MODAL_SUBSCRIBES)
        .wait_visible_element(LocatorsForFooterMenu.CHECKED_CHECKBOX_IN_MODAL_SUBSCRIBES)  # Жду появления флажка в чекбоксе
    )

    assert footer.is_field_filled(LocatorsForFooterMenu.INPUT_EMAIL_IN_MODAL_SUBSCRIBES), 'После ввода почты в поле не появилось значение'
    assert footer.is_checkbox_checked(LocatorsForFooterMenu.CHECKED_CHECKBOX_IN_MODAL_SUBSCRIBES), 'Флажок в чекбоксе не появился'


@allure.feature('Модалка подписки на рассылку в футере')
@allure.story('Проверить наличие ошибок под пустыми обязательными полями')
@pytest.mark.parametrize(
    'locator, expected_text, field_name',
    [
        (LocatorsForFooterMenu.ERROR_UNDER_INPUT_EMAIL_IN_MODAL_SUBSCRIBES, 'заполните это поле', 'Email'),
        (LocatorsForFooterMenu.ERROR_UNDER_CAPTCHA_IN_MODAL_SUBSCRIBES, 'пройдите проверку', 'Капча'),
        (LocatorsForFooterMenu.ERROR_UNDER_CHECKBOX_IN_MODAL_SUBSCRIBES, 'согласитесь с условиями', 'Чекбокс')
    ]
)
@pytest.mark.smoke
def test_check_all_errors_modal_subscribes(open_subscribe_modal_in_footer, locator, expected_text, field_name):
    """ Тест проверяет, что по клику кнопки "Подписаться" (без заполнения всех обязательных полей) под полями отображаются ошибки """
    footer = open_subscribe_modal_in_footer  # Фикстура с предварительными шагами: Перейти на главную > Пролистать до блока подписки в футере + Клик по кнопке "Подписаться" в футере (открытие модалки "Подписка на рассылку")

    (
        footer.click_element(LocatorsForFooterMenu.BTN_SUBSCRIBES_IN_MODAL_SUBSCRIBES)
        .wait_visible_element(locator)  # Жду появления ошибок под полями
    )

    error_msg = footer.check_text(locator)
    assert expected_text in error_msg.lower(), f'Ожидаемый текст ошибки "{expected_text}" под полем "{field_name}", получили: "{error_msg}"'


@allure.feature('Модалка подписки на рассылку в футере')
@allure.story('Проверить наличие ошибки "Неверный формат" под полем E-mail')
@pytest.mark.parametrize(
    'email',
    [
        ('abcdgmail.com'),
        ('абвгд@mail.ru')
    ]
)
@pytest.mark.smoke
def test_check_errors_email_modal_subscribes(open_subscribe_modal_in_footer, email):
    """ Тест проверяет отображение ошибки "Неверный формат" под полем E-mail """
    footer = open_subscribe_modal_in_footer  # Фикстура с предварительными шагами: Перейти на главную > Пролистать до блока подписки в футере + Клик по кнопке "Подписаться" в футере (открытие модалки "Подписка на рассылку")

    (
        footer.enter_text(LocatorsForFooterMenu.INPUT_EMAIL_IN_MODAL_SUBSCRIBES, email)
        .click_element(LocatorsForFooterMenu.BTN_SUBSCRIBES_IN_MODAL_SUBSCRIBES)
        .wait_visible_element(LocatorsForFooterMenu.ERROR_UNDER_INPUT_EMAIL_IN_MODAL_SUBSCRIBES)  # Жду появления ошибки под полем "E-mail"
    )

    error_msg = footer.check_text(LocatorsForFooterMenu.ERROR_UNDER_INPUT_EMAIL_IN_MODAL_SUBSCRIBES)
    assert 'неверный формат' in error_msg.lower(), f'Ожидали ошибку про "неверный формат", получили: "{error_msg}"'
