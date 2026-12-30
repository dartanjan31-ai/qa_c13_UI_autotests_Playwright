import os
from datetime import date, timedelta

from dotenv import load_dotenv
from playwright.sync_api import expect

load_dotenv()
BASE_URL = os.getenv("BASE_URL")


def test_successful_order(page):
    """Позитивный сценарий: заполнить все поля, успешно оформить заказ"""
    page.goto(BASE_URL)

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
    page.get_by_placeholder("Когда привезти самокат").click()
    page.locator("button[aria-label='Next Month']").click()
    page.get_by_text("1", exact=True).click()

    page.get_by_text("Срок аренды").click()
    page.get_by_text("сутки", exact=True).click()

    page.get_by_label("чёрный жемчуг").check()
    page.get_by_placeholder("Комментарий для курьера").fill("Позвонить за час")

    page.get_by_role("button", name="Заказать").last.click()
    page.get_by_role("button", name="Да", exact=True).click()

    expect(page.get_by_text("Номер заказа", exact=False)).to_be_visible()


def test_empty_required_field(page):
    """Негативный сценарий: оставить обязательное поле пустым, проверить ошибку валидации"""
    page.goto(BASE_URL)
    page.get_by_role("button", name="Заказать").first.click()

    page.get_by_placeholder("Фамилия").fill("Иванов")
    page.get_by_placeholder("Адрес: куда привезти заказ").fill("ул. Примерная, д. 1")
    page.get_by_placeholder("Станция метро").click()
    page.get_by_text("Черкизовская").click()
    page.get_by_placeholder("Телефон: на него позвонит курьер").fill("+79991234567")

    page.get_by_role("button", name="Далее").click()

    expect(page.get_by_text("Введите корректное имя")).to_be_visible()


def test_invalid_phone_format(page):
    """Негативный сценарий: неверный формат телефона, проверить ошибку валидации"""
    page.goto(BASE_URL)
    page.get_by_role("button", name="Заказать").first.click()

    page.get_by_placeholder("Имя").fill("Иван")
    page.get_by_placeholder("Фамилия").fill("Иванов")
    page.get_by_placeholder("Адрес: куда привезти заказ").fill("ул. Примерная, д. 1")
    page.get_by_placeholder("Станция метро").click()
    page.get_by_text("Черкизовская").click()
    page.get_by_placeholder("Телефон: на него позвонит курьер").fill("12345")

    page.get_by_role("button", name="Далее").click()

    expect(page.get_by_text("Введите корректный номер")).to_be_visible()