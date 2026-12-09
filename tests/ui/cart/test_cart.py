import pytest
import allure

from locators.cart.cart_locators import LocatorsForCart

#    СЮДА ЕЩЁ НУЖНО БУДЕТ ДОБАВИТЬ ТЕСТОВ ДЛЯ УДАЛЕНИЯ/ВОССТАНОВЛЕНИЯ КАРТОЧКИ ИЗ/В КОРЗИНЕ + ПОЛНОЕ ОЧИЩЕНИЕ КОРЗИНЫ
@allure.feature('Корзина')
@allure.story('Общие проверки интерфейса страницы "Корзина"')
@pytest.mark.smoke
def test_go_to_cart(browser, fixture_for_cart_testing):
    """ Проверить, что на странице корзины есть все обязательные элементы """
    cart = fixture_for_cart_testing  # Фикстура с предварительными шагами: Перейти на страницу с товарами > Добавить товар в корзину > Перейти в корзину > Подождать полной загрузки страницы раздела (появления заголовка)
    (
        cart.click_element(LocatorsForCart.BUTTON_PLUS)
        .click_element(LocatorsForCart.BUTTON_PLUS)
    )

    assert "/basket/" in browser.current_url, 'В URL нет /basket/: Переход на страницу раздела "Корзина" не произошел'
    assert "корзина" in cart.check_text(LocatorsForCart.TITLE_ON_PAGE).lower(), \
        f'Ожидали заголовок про "корзина", получили: "{cart.check_text(LocatorsForCart.TITLE_ON_PAGE).lower()}"'
    assert cart.is_visible_element(LocatorsForCart.CARD_IN_BASKET), 'Карточка товара в корзине отсутствует'
    assert cart.is_visible_element(LocatorsForCart.TITLE_ADDED_CARD), 'В карточке товара отсутствует название'
    assert cart.is_visible_element(LocatorsForCart.PRICE_IN_CARD), 'В карточке товара отсутствует стоимость'
    assert cart.is_visible_element(LocatorsForCart.PRICE_IN_ITOGO_BLOCK), 'В блоке "Итого" отсутствует итоговая стоимость заказа'
    assert cart.is_visible_element(LocatorsForCart.INPUT_PROMOCODE), 'В блоке "Итого" отсутствует поле ввода промокода'
    assert cart.is_visible_element(LocatorsForCart.BUTTON_OFORMLENIE), 'В блоке "Итого" отсутствует кнопка "Перейти к оформлению"'
    assert cart.is_visible_element(LocatorsForCart.BUTTON_BUY_IN_ONE_CLICK), 'В блоке "Итого" отсутствует кнопка "Купить в 1 клик"'
    assert cart.is_visible_element(LocatorsForCart.BUTTON_CLEAN_BASKET), 'В блоке "Итого" отсутствует кнопка "Очистить корзину"'


@allure.feature('Корзина')
@allure.story('Изменение количества товара кнопкой "+"')
@pytest.mark.smoke
def test_add_card_in_basket(fixture_for_cart_testing):
    """ Проверить, что клик по "+" увеличивается количество и итоговая сумма заказа """
    cart = fixture_for_cart_testing  # Фикстура с предварительными шагами: Перейти на страницу с товарами > Добавить товар в корзину > Перейти в корзину > Подождать полной загрузки страницы раздела (появления заголовка)

    old_count_card = cart.get_count(LocatorsForCart.COUNT_TOVAROV)  # Количество товаров в карточке товара ДО клика "+"
    old_total_price = cart.get_text(LocatorsForCart.PRICE_IN_ITOGO_BLOCK)  # Итоговоая стоимость заказа в блоке "Итого" ДО клика "+"

    (
        cart.click_element(LocatorsForCart.BUTTON_PLUS)
        .click_element(LocatorsForCart.BUTTON_PLUS)  # Нужен ещё один клик, т.к. используемый для теста товар в сумме только 900 даёт (для оформления нужно >1000р)
        .is_invisible_element(LocatorsForCart.MINIMAL_SUM_ZAKAZA)  # Жду пересчёта количества товаров: Когда исчезнет текстовка: "Минимальная сумма заказа..."
    )

    new_count_card = cart.get_count(LocatorsForCart.COUNT_TOVAROV)  # Количество товаров в карточке товара ПОСЛЕ клика "+"
    new_total_price = cart.get_text(LocatorsForCart.PRICE_IN_ITOGO_BLOCK)  # Итоговоая стоимость заказа в блоке "Итого" ПОСЛЕ клика "+"

    assert new_count_card == old_count_card + 2, \
        f'Количество товаров не увеличилось на 2: Было = {old_count_card}, стало = {new_count_card}'
    assert new_total_price != old_total_price, \
        f'Итоговая стоимость заказа не увеличилась: Было = {old_total_price}, стало = {new_total_price}'


@allure.feature('Корзина')
@allure.story('Проверяем, что по клику кнопки "урна": карточка удаляется из корзины, появляется кнопка "Восстановить" и под полем "Промокод" появляется текстовка')
@pytest.mark.smoke
def test_delete_card_in_basket(fixture_for_cart_testing):
    """ Проверить, что по клику кнопки "урна" (удалить):
            1) Карточка удаляется из корзины
            2) Появляется кнопка "Восстановить"
            3) Под полем "Промокод" появляется текстовка: "Минимальная сумма заказа..."
    """
    cart = fixture_for_cart_testing  # Фикстура с предварительными шагами: Перейти на страницу с товарами > Добавить товар в корзину > Перейти в корзину > Подождать полной загрузки страницы раздела (появления заголовка)

    (
        cart.click_element(LocatorsForCart.BUTTON_PLUS)
        .click_element(LocatorsForCart.BUTTON_PLUS)  # Нужен ещё один клик, т.к. используемый для теста товар в сумме только 900 даёт (для оформления нужно >1000р)
        .is_invisible_element(LocatorsForCart.MINIMAL_SUM_ZAKAZA)  # Жду исчезновения текстовки: "Минимальная сумма заказа..." // можно заменить на ожидание появления кнопки "Купить в 1 клик"
        .click_element(LocatorsForCart.BUTTON_DELETE_CARD)  # Клик по кнопке "урна" (удалить)
        .wait_visible_element(LocatorsForCart.BUTTON_REPEAT_DELETE_CARD)  # Жду появления кнопки "Восстановить"
    )

    assert "был удален из корзины" in cart.check_text(LocatorsForCart.MSG_AFTER_DELETE_CARD).lower(), \
        f'Ожидали текстовку про "был удален из корзины", получили: "{cart.check_text(LocatorsForCart.MSG_AFTER_DELETE_CARD).lower()}"'
    assert "восстановить" in cart.check_text(LocatorsForCart.BUTTON_REPEAT_DELETE_CARD).lower(), \
        f'Ожидали кнопку с названием "восстановить", получили: "{cart.check_text(LocatorsForCart.BUTTON_REPEAT_DELETE_CARD).lower()}"'
    assert cart.is_visible_element(LocatorsForCart.MINIMAL_SUM_ZAKAZA), 'После удаления товара в блоке "Итого" нет текстовки: "Минимальная сумма заказа..."'


@allure.feature('Корзина > Блок "Итого"')
@allure.story('Проверить отображение ошибки под полем промокода')
@pytest.mark.smoke
def test_invalid_promocode(fixture_for_cart_testing):
    """ Проверка ошибки после ввода недействительного промокода """
    cart = fixture_for_cart_testing  # Фикстура с предварительными шагами: Перейти на страницу с товарами > Добавить товар в корзину > Перейти в корзину > Подождать полной загрузки страницы раздела (появления заголовка)

    (
        cart.enter_text(LocatorsForCart.INPUT_PROMOCODE, '123')
        .press_enter(LocatorsForCart.INPUT_PROMOCODE)  # Клик Enter для применения промокода
        .wait_visible_element(LocatorsForCart.MSG_AFTER_ENTER_PROMOCODE)  # Жду появления ошибки под полем промокода
    )

    assert "не найден" in cart.check_text(LocatorsForCart.MSG_AFTER_ENTER_PROMOCODE).lower(), \
        f'Ожидали ошибку про "не найден", получили: "{cart.check_text(LocatorsForCart.MSG_AFTER_ENTER_PROMOCODE).lower()}"'
