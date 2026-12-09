from selenium.webdriver.common.by import By


class LocatorsForCart:
    """" Локаторы элементов корзины """

    # ==================================================================================================================
    # КОРЗИНА
    # ==================================================================================================================
    TITLE_ON_PAGE = (By.CSS_SELECTOR, 'div.topic h1#pagetitle')  # Заголовок "Корзина"
    TITLE_BASKET_IS_EMPTY = (By.CSS_SELECTOR, 'div.bx-sbb-empty-cart-container div.bx-sbb-empty-cart-text')  # Заголовок на странице, когда она полностью пустая

    # ==================================================================================================================
    # КОРЗИНА > КАРТОЧКА ДОБАВЛЕННОГО ТОВАРА :
    # ==================================================================================================================
    CARD_IN_BASKET = (By.ID, 'basket-items-list-container')
    TITLE_ADDED_CARD = (By.CSS_SELECTOR, 'h2.basket-item-info-name span[data-entity="basket-item-name"]')  # Название товара
    PRICE_IN_CARD = (By.CSS_SELECTOR, 'td.basket-items-list-item-price div.basket-item-price-current-value')  # Стоимость товара

    # ==================================================================================================================
    # КОРЗИНА > КАРТОЧКА ДОБАВЛЕННОГО ТОВАРА > Управление количеством товаров (внутри карточки) :
    # ==================================================================================================================
    COUNT_TOVAROV = (By.CSS_SELECTOR, 'div.basket-item-amount-filed-block input.basket-item-amount-filed')  # Количество единиц товаров
    BUTTON_PLUS = (By.CSS_SELECTOR, 'div.basket-item-amount span[data-entity="basket-item-quantity-plus"]')  # Кнопка "+" (добавить ещё один товар)
    BUTTON_MINUS = (By.CSS_SELECTOR, 'div.basket-item-amount span[data-entity="basket-item-quantity-minus"]')  # Кнопка "-" (удалить один товар)
    BUTTON_DELETE_CARD = (By.CSS_SELECTOR, 'table#basket-item-table div.basket-item-block-actions span[data-entity="basket-item-delete"]')  # Кнопка удаления товара из корзины (урна)
    BUTTON_REPEAT_DELETE_CARD = (By.CSS_SELECTOR, 'table#basket-item-table a[data-entity="basket-item-restore-button"]')  # Кнопка восстановления удалённого товара
    MSG_AFTER_DELETE_CARD = (By.CSS_SELECTOR, 'div#basket-item-list div.basket-items-list-item-removed-container')  # Клик по кнопке "урна" > Сообщение "Товар ... был удален из корзины."

    # ==================================================================================================================
    #    КОРЗИНА > БЛОК "ИТОГО" :
    # ==================================================================================================================
    PRICE_IN_ITOGO_BLOCK = (By.CSS_SELECTOR, 'div.basket-total-outer div.basket-coupon-block-total-price-current')  # Итоговая стоимость заказа
    INPUT_PROMOCODE = (By.CSS_SELECTOR, 'div.basket-total-outer input.form-control')  # Поле ввода промокода
    BTN_PROMOCODE = (By.CSS_SELECTOR, 'div.basket-total-outer i.svg-inline-coupon')  # Кнопка применения промокода "->" (справа в поле ввода промокода)
    MSG_AFTER_ENTER_PROMOCODE = (By.CSS_SELECTOR, 'div.basket-total-outer span.basket-coupon-info__text')  # Сообщение "Не найден" после ввода промика
    BUTTON_OFORMLENIE = (By.CSS_SELECTOR, 'div.basket-total-outer button.basket-btn-checkout')  # Кнопка "Перейти к оформлению" (если же заказ <1000р, то это локатор кнопки "В каталог")
    BUTTON_BUY_IN_ONE_CLICK = (By.CSS_SELECTOR, 'div.basket-total-outer button[data-entity="basket-checkout-button"]')  # Кнопка "Купить в 1 клик"
    BUTTON_CLEAN_BASKET = (By.CSS_SELECTOR, 'div.basket-total-outer div.delete_all')  # Кнопка "Очистить корзину"
    MINIMAL_SUM_ZAKAZA = (By.CSS_SELECTOR, 'div.basket-total-outer div.icon_error_wrapper')  # Напоминалка под полем "Промокод" (просто её див) == Минимальная сумма заказа...
    VALUE_MINIMAL_SUM_ZAKAZA = (By.CSS_SELECTOR, 'div.basket-total-outer div.icon_error_block_basket')    # Текст напоминалки: "Минимальная сумма заказа 1 000 ₽ Пожалуйста, добавьте еще товаров в корзину"
