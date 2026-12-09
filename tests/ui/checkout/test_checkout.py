import pytest
import allure

from pages.cart.cart_page import Basket
from pages.checkout.checkout_page import CheckoutPage
from pages.catalog.listing_page import ListingPage

from locators.cart.cart_locators import LocatorsForCart
from locators.checkout.checkout_locators import LocatorsForCheckout


@allure.feature('Корзина > Оформление заказа')
@allure.story('Общая проверка всего интерфейса страницы')
@pytest.mark.smoke
def test_check_main_interface(browser, fixture_for_checkout_testing):
    """ Проверить полноту раздела "Оформление заказа": есть блоки, табы, поля, кнопки """
    checkout = fixture_for_checkout_testing  # Фикстура с предварительными шагами: Перейти на страницу с товарами > Добавить товар в корзину > Перейти в корзину > Нажать кнопку "Перейти к оформлению" > Подождать полной загрузки страницы раздела

    #    1. Общие проверки страницы "Оформление заказа" :
    assert "/order/" in browser.current_url, 'Переход на страницу "Оформление заказа" не произошел'
    assert "оформление" in checkout.check_text(LocatorsForCheckout.TITLE_ON_PAGE).lower(), \
        f'Ожидали заголовок про оформление, получили: "{checkout.check_text(LocatorsForCheckout.TITLE_ON_PAGE).lower()}"'
    assert checkout.is_visible_element(LocatorsForCheckout.BLOCK_POKUPATEL), 'Блока "Покупатель" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.BLOCK_DOSTAVKA), 'Блока "Способ доставки" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.BLOCK_ITOGO), 'Блока "Итого" на странице нет'

    #    2. Проверки таба "Физическое лицо" :
    assert checkout.is_visible_element(LocatorsForCheckout.INPUT_ENTER_FIO_1), 'Поля "ФИО" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.INPUT_ENTER_EMAIL_1),'Поля "E-mail" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.INPUT_ENTER_PHONE_1), 'Поля "Телефон" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.BTN_PRODOL_1), 'Кнопки "Продолжить" на странице нет'

    (
        checkout.wait_visible_element(LocatorsForCheckout.TAB_LEGAL)  # Жду перед кликом, когда таб "Юридическое лицо" станет видимым на странице оформления
        .click_element(LocatorsForCheckout.TAB_LEGAL)  # Кликаю по табу "Юридическое лицо"
        .wait_visible_element(LocatorsForCheckout.INPUT_ENTER_OPERATOR_EDO)  # Жду полной прогрузки таба (когда в нём появится поле "ЭДО")
    )
    #    3. Проверки таба "Юридическое лицо" :
    assert checkout.is_visible_element(LocatorsForCheckout.INPUT_ENTER_COMPANY_NAME), 'Поля "Название компании" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.INPUT_ENTER_ADRESS_COMPANY), 'Поля "Юридический адрес" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.INPUT_ENTER_INN), 'Поля "ИНН" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.INPUT_ENTER_KPP), 'Поля "КПП" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.INPUT_ENTER_CONTACT_NAME), 'Поля "Контактное лицо" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.INPUT_ENTER_EMAIL_2), 'Поля "E-mail" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.INPUT_ENTER_PHONE_2), 'Поля "Телефон" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.INPUT_ENTER_OPERATOR_EDO), 'Поля "Оператор ЭДО" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.BTN_PRODOL_2), 'Кнопки "Продолжить" на странице нет'

    (
        checkout.wait_visible_element(LocatorsForCheckout.BTN_IZMENIT_1)  # Жду перед кликом, когда кнопка "Изменить" в блоке "Способ доставки" станет видимой
        .click_element(LocatorsForCheckout.BTN_IZMENIT_1)  # Кликаю по кнопке "Изменить"
        .wait_visible_element(LocatorsForCheckout.INPUT_ENTER_COMMENT_1)  # Жду полной прогрузки блока (когда в нём появится поле "Комментарий к заказу")
    )
    #    4. Проверки блока "Способ доставки > Доставка компанией" :
    assert checkout.is_visible_element(LocatorsForCheckout.INPUT_ENTER_ADRESS), 'Поля "Адрес доставки" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.INPUT_ENTER_INDEX), 'Поля "Индекс" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.INPUT_ENTER_COMMENT_1), 'Поля "Комментарий к заказу" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.BTN_PRODOL_3), 'Кнопки "Продолжить" на странице нет'

    (
        checkout.wait_visible_element(LocatorsForCheckout.RADIO_SAMOVYVOZ)  # Жду кликабельности радио-кнопки "Самовывоз"
        .click_element(LocatorsForCheckout.RADIO_SAMOVYVOZ)  # Кликаю по радиокнопке "Самовывоз"
        .wait_visible_element(LocatorsForCheckout.KARTA)  # Жду появления Яндекс-карты в блоке "Способ доставки > Самовывоз..."
    )
    #    5. Проверки блока "Способ доставки > Самовывоз" :
    assert checkout.is_visible_element(LocatorsForCheckout.KARTA), 'Яндекс-карты на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.INPUT_ENTER_COMMENT_2), 'Поля "Комментарий к заказу" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.BTN_PRODOL_3), 'Кнопки "Продолжить" на странице нет'

    checkout.wait_visible_element(LocatorsForCheckout.INPUT_ENTER_PROMOCODE)  # Жду, когда блок "Итого" отрисуется на странице (когда в нём появится поле "Введите промокод")
    #    6. Проверки блока "Итого" :
    assert checkout.is_visible_element(LocatorsForCheckout.INPUT_ENTER_PROMOCODE), 'Поля "Введите промокод или сертификат" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.BTN_OFORM_ZAKAZ), 'Кнопки "Оформить заказ" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.CHECKBOX_1), 'Поля-чекбокса "Продолжая, вы соглашаетесь с политикой конфиденциальности" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.CHECKBOX_2), 'Поля-чекбокса "Продолжая, вы соглашаетесь с публичной офертой" на странице нет'
    assert checkout.is_visible_element(LocatorsForCheckout.CHECKBOX_3), 'Поля-чекбокса "Продолжая, вы соглашаетесь на маркетинговые рассылки" на странице нет'


@allure.feature('Корзина > Оформление заказа')
@allure.story('Проверка успешного ввода данных в форму оформления заказа: Физ.лицо + Доставка + Итого')
@pytest.mark.smoke
def test_successful_checkout_data_entry_physical_person(fixture_for_checkout_testing):
    """ Проверка успешного ввода данных в форму оформления заказа: Физ.лицо + Доставка + Итого """
    checkout = fixture_for_checkout_testing  # Фикстура с предварительными шагами: Перейти на страницу с товарами > Добавить товар в корзину > Перейти в корзину > Нажать кнопку "Перейти к оформлению" > Подождать полной загрузки страницы раздела

    #    Заполняю поля блока: "Покупатель > Физическое лицо" :
    (
        checkout.enter_text(LocatorsForCheckout.INPUT_ENTER_FIO_1, 'ФИО')
        .enter_text(LocatorsForCheckout.INPUT_ENTER_EMAIL_1, 'pochta@gmail.com')
        .enter_text(LocatorsForCheckout.INPUT_ENTER_PHONE_1, '79294558811')
    )
    assert checkout.is_field_filled(LocatorsForCheckout.INPUT_ENTER_FIO_1), 'Поле ФИО осталось пустым после ввода!'
    assert checkout.is_field_filled(LocatorsForCheckout.INPUT_ENTER_EMAIL_1), 'Поле E-mail осталось пустым после ввода!'
    assert checkout.is_field_filled(LocatorsForCheckout.INPUT_ENTER_PHONE_1), 'Поле Телефон осталось пустым после ввода!'

    #    Заполняю поля блока: "Способ доставки > Доставка транспортной компанией или Озон Доставкой" :
    (
        checkout.click_element(LocatorsForCheckout.BTN_IZMENIT_1)  # Кликаю кнопку "Изменить"
        .wait_visible_element(LocatorsForCheckout.BTN_PRODOL_3)  # Жду полной прогрузки блока: когда появиться кнопка "Продолжить"
        .clear_field(LocatorsForCheckout.INPUT_ENTER_INDEX)  # Очищаю поле "Индекс", т.к. оно по умолчанию предзаполнено
        .enter_text(LocatorsForCheckout.INPUT_ENTER_ADRESS, 'Москва')
        .enter_text(LocatorsForCheckout.INPUT_ENTER_INDEX, '8081001')
        .enter_text(LocatorsForCheckout.INPUT_ENTER_COMMENT_1, 'Тест заполнения полей')
    )
    assert checkout.is_field_filled(LocatorsForCheckout.INPUT_ENTER_ADRESS), 'Поле Адрес доставки осталось пустым после ввода!'
    assert checkout.is_field_filled(LocatorsForCheckout.INPUT_ENTER_INDEX), 'Поле Индекс осталось пустым после ввода!'
    assert checkout.is_field_filled(LocatorsForCheckout.INPUT_ENTER_COMMENT_1), 'Поле Комментарии к заказу осталось пустым после ввода!'

    #    Заполняю поля блока: "Итого" :
    (
        checkout.enter_text(LocatorsForCheckout.INPUT_ENTER_PROMOCODE, 'test_promo')
        .press_enter(LocatorsForCheckout.INPUT_ENTER_PROMOCODE)  # Жму клавишу ENTER, чтобы промик применился
        .wait_visible_element(LocatorsForCheckout.MSG_AFTER_ENTER_INVALIDATE_PROMOCODE)  # Жду появления сообщения под полем о применении промика
        .click_element(LocatorsForCheckout.CHECKBOX_1)
        .click_element(LocatorsForCheckout.CHECKBOX_2)
        .click_element(LocatorsForCheckout.CHECKBOX_3)
    )

    assert 'не найден' in checkout.check_text(LocatorsForCheckout.MSG_AFTER_ENTER_INVALIDATE_PROMOCODE).lower(), \
        f'Ожидали сообщение про Не найден, получили: "{checkout.check_text(LocatorsForCheckout.MSG_AFTER_ENTER_INVALIDATE_PROMOCODE).lower()}"'
    assert checkout.is_checkbox_checked(LocatorsForCheckout.CHECKED_CHECKBOX_1), 'В первом чекбоксе нет флажка'
    assert checkout.is_checkbox_checked(LocatorsForCheckout.CHECKED_CHECKBOX_2), 'Во втором чекбоксе нет флажка'
    assert checkout.is_checkbox_checked(LocatorsForCheckout.CHECKED_CHECKBOX_3), 'В третьем чекбоксе нет флажка'


@allure.feature('Корзина > Оформление заказа')
@allure.story('Проверка успешного ввода данных в форму оформления заказа: Юр.лицо + Самовывоз')
@pytest.mark.smoke
def test_successful_checkout_data_entry_legal_person(fixture_for_checkout_testing):
    """ Проверка успешного ввода данных в форму оформления заказа: Юр.лицо + Самовывоз """
    checkout = fixture_for_checkout_testing  # Фикстура с предварительными шагами: Перейти на страницу с товарами > Добавить товар в корзину > Перейти в корзину > Нажать кнопку "Перейти к оформлению" > Подождать полной загрузки страницы раздела

    #    Заполняю поля блока: "Покупатель > Юридическое лицо" :
    (
        checkout.click_element(LocatorsForCheckout.TAB_LEGAL)  # Переключаюсь на таб "Юридическое лицо"
        .wait_visible_element(LocatorsForCheckout.BTN_PRODOL_3)  # Жду полной загрузки блока: когда в нём появится кнопка "Продолжить"
        .enter_text(LocatorsForCheckout.INPUT_ENTER_COMPANY_NAME, 'testCompanyName')
        .enter_text(LocatorsForCheckout.INPUT_ENTER_ADRESS_COMPANY, 'г.Москва ул.Красная площадь')
        .enter_text(LocatorsForCheckout.INPUT_ENTER_INN, '735286518')
        .enter_text(LocatorsForCheckout.INPUT_ENTER_KPP, '158/1')
        .enter_text(LocatorsForCheckout.INPUT_ENTER_CONTACT_NAME, 'Тестов Тест Тестович')
        .enter_text(LocatorsForCheckout.INPUT_ENTER_EMAIL_2, 'pochta@gmail.com')
        .enter_text(LocatorsForCheckout.INPUT_ENTER_PHONE_2, '79294558811')
        .enter_text(LocatorsForCheckout.INPUT_ENTER_OPERATOR_EDO, 'ЭДО')
    )
    assert checkout.is_field_filled(LocatorsForCheckout.INPUT_ENTER_COMPANY_NAME), 'Поле Название компании осталось пустым после ввода!'
    assert checkout.is_field_filled(LocatorsForCheckout.INPUT_ENTER_ADRESS_COMPANY), 'Поле Юридический адрес осталось пустым после ввода!'
    assert checkout.is_field_filled(LocatorsForCheckout.INPUT_ENTER_INN), 'Поле ИНН осталось пустым после ввода!'
    assert checkout.is_field_filled(LocatorsForCheckout.INPUT_ENTER_KPP), 'Поле КПП осталось пустым после ввода!'
    assert checkout.is_field_filled(LocatorsForCheckout.INPUT_ENTER_CONTACT_NAME), 'Поле Контактное лицо осталось пустым после ввода!'
    assert checkout.is_field_filled(LocatorsForCheckout.INPUT_ENTER_EMAIL_2), 'Поле E-mail осталось пустым после ввода!'
    assert checkout.is_field_filled(LocatorsForCheckout.INPUT_ENTER_PHONE_2), 'Поле Телефон осталось пустым после ввода!'
    assert checkout.is_field_filled(LocatorsForCheckout.INPUT_ENTER_OPERATOR_EDO), 'Поле Оператор ЭДО осталось пустым после ввода!'

    #    Заполняю поля блока: "Способ доставки > Самовывоз" :
    (
        checkout.click_element(LocatorsForCheckout.BTN_IZMENIT_1)  # Прожимаю кнопку "Изменить" (чтобы в блоке "Способ доставки" появились радиокнопки)
        .wait_visible_element(LocatorsForCheckout.RADIO_SAMOVYVOZ)  # Жду кликабельности радио-кнопки "Самовывоз"
        .click_element(LocatorsForCheckout.RADIO_SAMOVYVOZ)  # Прожимаю радиокнопку "Самовывоз"
        .wait_visible_element(LocatorsForCheckout.KARTA)  # Жду появления Яндекс-карты в блоке "Способ доставки > Самовывоз..."
        .enter_text(LocatorsForCheckout.INPUT_ENTER_COMMENT_2, 'Тестовый комментарий к заказу')  # Заполняю поле "Комментарий к заказу"
    )
    assert checkout.is_field_filled(LocatorsForCheckout.INPUT_ENTER_COMMENT_2), 'Поле Комментарии к заказу осталось пустым после ввода!'


@allure.feature('Корзина > Оформление заказа')
@allure.story('Проверка отображения ошибок на табах "Покупатель: Физическое лицо + Способ доставки: Доставка транспортной компанией или Озон Доставкой + Итого"')
@pytest.mark.smoke
def test_validation_errors_physical_person_and_delivery(fixture_for_checkout_testing):
    """ Проверка отображения ошибок на странице таба: "Покупатель: Физическое лицо + Способ доставки: Доставка транспортной компанией или Озон Доставкой" + Блок "Итого" """
    checkout = fixture_for_checkout_testing  # Фикстура с предварительными шагами: Перейти на страницу с товарами > Добавить товар в корзину > Перейти в корзину > Нажать кнопку "Перейти к оформлению" > Подождать полной загрузки страницы раздела

    (
        checkout.click_element(LocatorsForCheckout.BTN_IZMENIT_1)  # Кликаю по кнопке "Изменить"
        .wait_visible_element(LocatorsForCheckout.BTN_PRODOL_3)  # Жду полной прогрузки блока (должна появиться кнопка "Продолжить")
        .clear_field(LocatorsForCheckout.INPUT_ENTER_INDEX)  # Очищаю поле "Индекс" (т.к. оно по умолчанию предзаполнено и под ним 100% должна отобразиться ошибка)
        .wait_visible_element(LocatorsForCheckout.BTN_OFORM_ZAKAZ) # Жду полной прогрузки страницы (в "Итого" должна появиться кнопка "Продолжить")
        .click_element(LocatorsForCheckout.BTN_OFORM_ZAKAZ)  # Кликаю по кнопке "Оформить заказ"
        .wait_visible_element(LocatorsForCheckout.ERROR_MSG_UNDER_CHECKBOX_2)  # Жду появления ошибки под вторым чекбоксом
    )

    #    Ошибки в блоке "Покупатель": (алерт с ошибками: один алерт с 3 ошибками на разных строках (в HTML так: ошибка_1 <br> ошибка_2 <br> ошибка_3))
    assert 'оле "ф.и.о." обязатель' in checkout.check_text(LocatorsForCheckout.ERROR_ALERT_1).lower(), f'Ожидали ошибку про ...оле "ф.и.о." обязатель..., получили: "{checkout.check_text(LocatorsForCheckout.ERROR_ALERT_1).lower()}"'
    assert 'оле "e-mail" обязатель' in checkout.check_text(LocatorsForCheckout.ERROR_ALERT_1).lower(), f'Ожидали ошибку про ...оле "e-mail" обязатель..., получили: "{checkout.check_text(LocatorsForCheckout.ERROR_ALERT_1).lower()}"'
    assert 'оле "телефон" обязатель' in checkout.check_text(LocatorsForCheckout.ERROR_ALERT_1).lower(), f'Ожидали ошибку про ...оле "телефон" обязатель..., получили: "{checkout.check_text(LocatorsForCheckout.ERROR_ALERT_1).lower()}"'
    #    Ошибки в блоке "Покупатель": (ошибки под обязательными инпутами)
    assert 'оле "ф.и.о." обязатель' in checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_FIO_INPUT).lower(), f'Ожидали ошибку про ...оле "ф.и.о." обязатель..., получили: "{checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_FIO_INPUT).lower()}"'
    assert 'оле "e-mail" обязатель' in checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_EMAIL_INPUT).lower(), f'Ожидали ошибку про ...оле "e-mail" обязатель..., получили: "{checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_EMAIL_INPUT).lower()}"'
    assert 'оле "телефон" обязатель' in checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_PHONE_INPUT).lower(), f'Ожидали ошибку про ...оле "телефон" обязатель..., получили: "{checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_PHONE_INPUT).lower()}"'

    #    Ошибки в блоке "Способ доставки": (ошибки под обязательными инпутами)
    assert 'оле "индекс" обязатель' in checkout.check_text(LocatorsForCheckout.ERROR_ALERT_2).lower(), f'Ожидали ошибку про ...оле "индекс" обязатель..., получили: "{checkout.check_text(LocatorsForCheckout.ERROR_ALERT_2).lower()}"'
    assert 'оле "индекс" обязатель' in checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_INPUT_INDEX).lower(), f'Ожидали ошибку про ...оле "индекс" обязатель..., получили: "{checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_INPUT_INDEX).lower()}"'

    #    Ошибки в блоке "Итого": (ошибки под обязательными чекбоксами)
    assert 'огласитесь с услов' in checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_CHECKBOX_1).lower(), f'Ожидали ошибку про ...огласитесь с услов..., получили: "{checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_CHECKBOX_1).lower()}"'
    assert 'огласитесь с услов' in checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_CHECKBOX_2).lower(), f'Ожидали ошибку про ...огласитесь с услов..., получили: "{checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_CHECKBOX_2).lower()}"'


@allure.feature('Корзина > Оформление заказа')
@allure.story('Проверка ошибок на табах "Покупатель: Юридическое лицо + Способ доставки: Самовывоз"')
@pytest.mark.smoke
def test_validation_errors_legal_person_and_pickup(fixture_for_checkout_testing):
    """ Проверка отображения ошибок на странице таба: "Покупатель: Юридическое лицо + Способ доставки: Самовывоз" """
    checkout = fixture_for_checkout_testing  # Фикстура с предварительными шагами: Перейти на страницу с товарами > Добавить товар в корзину > Перейти в корзину > Нажать кнопку "Перейти к оформлению" > Подождать полной загрузки страницы раздела

    (
        checkout.click_element(LocatorsForCheckout.TAB_LEGAL)  # Кликаю по табу "Юридическое лицо"
        .wait_visible_element(LocatorsForCheckout.INPUT_ENTER_OPERATOR_EDO)  # Жду, когда в блоке "Юридическое лицо" появится поле "ЭДО"
        .click_element(LocatorsForCheckout.BTN_IZMENIT_1)  # Кликаю по кнопке "Изменить"
        .wait_visible_element(LocatorsForCheckout.RADIO_SAMOVYVOZ)  # Жду кликабельности радио-кнопки "Самовывоз"
        .click_element(LocatorsForCheckout.RADIO_SAMOVYVOZ)  # Кликаю по радио-кнопке "Самовывоз"
        .wait_visible_element(LocatorsForCheckout.KARTA)  # Жду, когда появится Яндекс-карта
        .click_element(LocatorsForCheckout.BTN_OFORM_ZAKAZ)  # Кликаю по кнопке "Оформить заказ"
        .wait_visible_element(LocatorsForCheckout.ERROR_MSG_UNDER_INPUT_ENTER_EMAIL_2)  # Жду появления ошибки под полем "E-mail"
    )

    #    Ошибки в блоке "Покупатель": (алерт: один алерт с 3 ошибками на разных строках (в HTML так: ошибка_1 <br> ошибка_2 <br> ошибка_3))
    assert 'оле "название компании" обязатель' in checkout.check_text(LocatorsForCheckout.ERROR_ALERT_1).lower(), \
        f'Ожидали ошибку про ...оле "название компании" обязатель..., получили: "{checkout.check_text(LocatorsForCheckout.ERROR_ALERT_1).lower()}"'
    assert 'оле "контактное лицо" обязатель' in checkout.check_text(LocatorsForCheckout.ERROR_ALERT_1).lower(), \
        f'Ожидали ошибку про ...оле "контактное лицо" обязатель..., получили: "{checkout.check_text(LocatorsForCheckout.ERROR_ALERT_1).lower()}"'
    assert 'оле "e-mail" обязатель' in checkout.check_text(LocatorsForCheckout.ERROR_ALERT_1).lower(), \
        f'Ожидали ошибку про ...оле "e-mail" обязатель..., получили: "{checkout.check_text(LocatorsForCheckout.ERROR_ALERT_1).lower()}"'
    #    Ошибки в блоке "Покупатель": (ошибки под обязательными инпутами)
    assert 'оле "название компании" обязатель' in checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_INPUT_ENTER_NAME_COMPANY).lower(), \
        f'Ожидали ошибку про ...оле "название компании" обязатель..., получили: "{checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_INPUT_ENTER_NAME_COMPANY).lower()}"'
    assert 'оле "контактное лицо" обязатель' in checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_INPUT_ENTER_CONTACT_NAME).lower(), \
        f'Ожидали ошибку про ...оле "контактное лицо" обязатель..., получили: "{checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_INPUT_ENTER_CONTACT_NAME).lower()}"'
    assert 'оле "e-mail" обязатель' in checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_INPUT_ENTER_EMAIL_2).lower(), \
        f'Ожидали ошибку про ...оле "e-mail" обязатель..., получили: "{checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_INPUT_ENTER_EMAIL_2).lower()}"'


@allure.feature('Корзина > Оформление заказа')
@allure.story('Проверка уникальных ошибок в поле "Телефон"')
@pytest.mark.parametrize(
    'phone, expected_error_text', [
        ('92947929479294', 'неверный номер'),  # Неверный номер
        ('9999999999999', 'неверный код страны'),  # Неверный код страны
        ('79294', 'номер слишком короткий'),  # Номер слишком короткий
        ('1 514-124-124141', 'номер слишком длинный')  # Номер слишком длинный
    ]
)
@pytest.mark.smoke
def test_check_uniq_errors_phone_field(fixture_for_checkout_testing, phone, expected_error_text):
    """ Проверить, что при вводе некорректного номера под полем "Телефон" отображаются ошибки: "Неверный номер, Неверный код страны, Номер слишком короткий/длинный" """
    checkout = fixture_for_checkout_testing  # Фикстура с предварительными шагами: Перейти на страницу с товарами > Добавить товар в корзину > Перейти в корзину > Нажать кнопку "Перейти к оформлению" > Подождать полной загрузки страницы раздела

    #    1) Проверка ошибок в поле "Телефон" блока "Физическое лицо":
    (
        checkout.wait_visible_element(LocatorsForCheckout.BTN_PRODOL_1)  # Жду полной загрузки блока: когда в неём появится кнопка "Продолжить"
        .enter_text(LocatorsForCheckout.INPUT_ENTER_PHONE_1, phone)
        .click_element(LocatorsForCheckout.BTN_PRODOL_1)  # Кликаю по кнопки "Продолжить", чтобы под полем появилось сообщение об ошибке
        .wait_visible_element(LocatorsForCheckout.ERROR_MSG_UNDER_PHONE_INPUT)  # Жду появления ошибки под полем "Телефон"
    )

    fact_error_msg_in_personal_block = checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_PHONE_INPUT)
    assert expected_error_text in fact_error_msg_in_personal_block.lower(), f'Под полем "Телефон" ожидали ошибку "{expected_error_text}", получили: "{fact_error_msg_in_personal_block}"'
    #    2) Проверка ошибок в поле "Телефон" блока "Юридическое лицо":
    (
        checkout.click_element(LocatorsForCheckout.TAB_LEGAL)  # Переключаюсь на таб "Юридическое лицо"
        .wait_visible_element(LocatorsForCheckout.BTN_PRODOL_2)  # Жду полной загрузки блока: когда в нём появится кнопка "Продолжить"
        .enter_text(LocatorsForCheckout.INPUT_ENTER_PHONE_2, phone)
        .click_element(LocatorsForCheckout.BTN_PRODOL_2)  # Кликаю по кнопки "Продолжить", чтобы под полем появилось сообщение об ошибке
        .wait_visible_element(LocatorsForCheckout.ERROR_MSG_UNDER_INPUT_ENTER_PHONE_2)  # Жду появления ошибки под полем "Телефон"
    )
    fact_error_msg_in_legal_block = checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_INPUT_ENTER_PHONE_2)
    assert expected_error_text in fact_error_msg_in_legal_block.lower(), f'Под полем "Телефон" ожидали ошибку "{expected_error_text}", получили: "{fact_error_msg_in_legal_block}"'


@allure.feature('Корзина > Оформление заказа')
@allure.story('Проверка уникальных ошибок в поле "E-mail"')  # там сейчас одна только != "Поле пустое"
@pytest.mark.parametrize(
    'email, expected_error_text', [
        ('@gmail', 'введен неверный e-mail'),
        ('danilagmail.com', 'введен неверный e-mail')
    ]
)
@pytest.mark.smoke
def test_check_uniq_errors_email_field(fixture_for_checkout_testing, email, expected_error_text):
    """ Проверить, что при вводе некорректного номера под полем "E-mail" отображаются ошибки: "Введен неверный e-mail" """
    checkout = fixture_for_checkout_testing  # Фикстура с предварительными шагами: Перейти на страницу с товарами > Добавить товар в корзину > Перейти в корзину > Нажать кнопку "Перейти к оформлению" > Подождать полной загрузки страницы раздела

    #    1) Проверка ошибок в поле "E-mail" блока "Физическое лицо":
    (
        checkout.wait_visible_element(LocatorsForCheckout.BTN_PRODOL_1)  # Жду полной загрузки блока: когда в нём появится кнопка "Продолжить"
        .enter_text(LocatorsForCheckout.INPUT_ENTER_EMAIL_1, email)
        .press_enter(LocatorsForCheckout.INPUT_ENTER_EMAIL_1)  # Жму клавишу ENTER, чтобы под полем появилось сообщение об ошибке
        .wait_visible_element(LocatorsForCheckout.ERROR_MSG_UNDER_EMAIL_INPUT)  # Жду появления ошибки под полем "E-mail"
    )

    fact_error_msg_in_personal_block = checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_EMAIL_INPUT)
    assert expected_error_text in fact_error_msg_in_personal_block.lower(), f'Под полем "Телефон" ожидали ошибку "{expected_error_text}", получили: "{fact_error_msg_in_personal_block}"'

    #    2) Проверка ошибок в поле "E-mail" блока "Юридическое лицо":
    (
        checkout.click_element(LocatorsForCheckout.TAB_LEGAL)  # Переключаюсь на таб "Юридическое лицо"
        .wait_visible_element(LocatorsForCheckout.BTN_PRODOL_2)  # Жду полной загрузки блока: когда в нём появится кнопка "Продолжить"
        .enter_text(LocatorsForCheckout.INPUT_ENTER_EMAIL_2, email)
        .press_enter(LocatorsForCheckout.INPUT_ENTER_EMAIL_2)  # Жму клавишу ENTER, чтобы под полем появилось сообщение об ошибке
        .wait_visible_element(LocatorsForCheckout.ERROR_MSG_UNDER_INPUT_ENTER_EMAIL_2)  # Жду появления ошибки под полем "E-mail"
    )
    fact_error_msg_in_legal_block = checkout.check_text(LocatorsForCheckout.ERROR_MSG_UNDER_INPUT_ENTER_EMAIL_2)
    assert expected_error_text in fact_error_msg_in_legal_block.lower(), f'Под полем "E-mail" ожидали ошибку "{expected_error_text}", получили: "{fact_error_msg_in_legal_block}"'
