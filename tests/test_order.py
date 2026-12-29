from datetime import date, timedelta
from playwright.sync_api import expect


def test_successful_order(page):
    """Позитивный сценарий: заполнить все поля, успешно оформить заказ"""
    page.goto("https://qa-scooter.praktikum-services.ru")

    # ===== Первая страница: Для кого самокат =====
    page.get_by_role("button", name="Заказать").first.click()

    page.get_by_placeholder("Имя").fill("Иван")
    page.get_by_placeholder("Фамилия").fill("Иванов")
    page.get_by_placeholder("Адрес: куда привезти заказ").fill("ул. Примерная, д. 1")
    page.get_by_placeholder("Станция метро").click()
    page.get_by_text("Черкизовская").click()
    page.get_by_placeholder("Телефон: на него позвонит курьер").fill("+79991234567")

    page.get_by_role("button", name="Далее").click()

    # ===== Вторая страница: Про аренду =====
    # Выбор даты: кликаем по полю, чтобы открыть календарь
    page.get_by_placeholder("Когда привезти самокат").click()

    tomorrow = date.today() + timedelta(days=1)
    if tomorrow.month != date.today().month:
        # Если завтра в следующем месяце, переключаем месяц
        # ВНИМАНИЕ: селектор нужно проверить вручную через F12
        page.locator(".calendar-header .next").click()

    # Кликаем по ячейке с номером "завтра"
    page.get_by_text(str(tomorrow.day), exact=True).click()

    # Срок аренды
    page.get_by_text("Срок аренды").click()
    page.get_by_text("сутки", exact=True).click()

    # Цвет самоката
    page.get_by_label("чёрный жемчуг").check()

    # Комментарий
    page.get_by_placeholder("Комментарий для курьера").fill("Позвонить за час")

      # Отправить заказ
    page.get_by_role("button", name="Заказать").last.click()

    # Подтвердить (если есть окно подтверждения)
    expect(page.get_by_text("Хотите оформить заказ?")).to_be_visible()
    page.get_by_role("button", name="Да", exact=True).click()

    # Проверить успех — использовать частичное совпадение текста
    expect(page.get_by_text("Номер заказа", exact=False)).to_be_visible()

def test_empty_required_field(page):
    """Негативный сценарий: оставить обязательное поле пустым, проверить ошибку валидации"""
    page.goto("https://qa-scooter.praktikum-services.ru")
    page.get_by_role("button", name="Заказать").first.click()

    # Не заполнять поле "Имя", остальные заполнить
    page.get_by_placeholder("Фамилия").fill("Иванов")
    page.get_by_placeholder("Адрес: куда привезти заказ").fill("ул. Примерная, д. 1")
    page.get_by_placeholder("Станция метро").click()
    page.get_by_text("Черкизовская").click()
    page.get_by_placeholder("Телефон: на него позвонит курьер").fill("+79991234567")

    page.get_by_role("button", name="Далее").click()

    # Проверить сообщение об ошибке валидации
    expect(page.get_by_text("Введите корректное имя")).to_be_visible()


def test_invalid_phone_format(page):
    """Негативный сценарий: неверный формат телефона, проверить ошибку валидации"""
    page.goto("https://qa-scooter.praktikum-services.ru")
    page.get_by_role("button", name="Заказать").first.click()

    page.get_by_placeholder("Имя").fill("Иван")
    page.get_by_placeholder("Фамилия").fill("Иванов")
    page.get_by_placeholder("Адрес: куда привезти заказ").fill("ул. Примерная, д. 1")
    page.get_by_placeholder("Станция метро").click()
    page.get_by_text("Черкизовская").click()
    page.get_by_placeholder("Телефон: на него позвонит курьер").fill("12345")  # неверный формат

    page.get_by_role("button", name="Далее").click()

    expect(page.get_by_text("Введите корректный номер")).to_be_visible()