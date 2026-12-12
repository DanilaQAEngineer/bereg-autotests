from selenium.webdriver.common.by import By


class LocatorsForProductCard:
    """ Локаторы элементов внутри карточки товара в листинге (на странице каталога) """

    BTN_ADDED_CARD_IN_COMPARE = (By.CSS_SELECTOR, 'div.item-action button[data-action="compare"]')  # В сравнение
    BTN_ADDED_CARD_IN_FAVORITE = (By.CSS_SELECTOR, 'div.item-action button[data-action="favorite"]')  # В избранное
    BTN_ADDED_CARD_IN_BASKET = (By.CSS_SELECTOR, 'div.buy_block span[data-action="basket"]')  # В корзину

    NOTICE_AFTER_ADDED_CARD = (By.CSS_SELECTOR, 'div.notice-surface div.notice__inner')  # Само уведомление об успешности добавления
    BTN_CLOSE_NOTICE = (By.CSS_SELECTOR, 'div.notice-surface i.svg')  # Кнопка Х в уведомлении
    TITLE_NOTICE_AFTER_ADDED_CARD = (By.CSS_SELECTOR, 'div.notice-surface div.notice__inner div.notice__title')  # Заголовок уведомления об успешности добавления

    PRODUCT_NAME = (By.CSS_SELECTOR, 'div.catalog-item a.dark_link')  # Локатор названия карточки (для дальнейшего перехода карточку товара)
    IMG_CARD = (By.CSS_SELECTOR, 'div.sticker--upper')  # Фото карточки товара на странице (чтобы попасть на кнопку - надо навести курсор на фото)
    BTN_FAST_WATCH = (By.CSS_SELECTOR, 'div.btn-default[data-name="fast_view"]')  # Кнопка "Быстрый просмотр"

