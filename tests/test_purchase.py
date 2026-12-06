from datetime import date

import pytest

from pages.purchase import PurchasePage


@pytest.mark.parametrize("mode", ["Купить", "Купить в кредит"])
@pytest.mark.parametrize("case,changes,expected", [
    ("approved", {}, "success"),
    ("declined", {"number": "4444 4444 4444 4442"}, "error"),
    ("month_zero", {"month": "00"}, "error"),
    ("month_13", {"month": "13"}, "error"),
    ("expired", {"year": "24"}, "error"),
    ("numeric_holder", {"holder": "123456"}, "error"),
    ("symbol_holder", {"holder": "@#$%"}, "error"),
    ("empty_holder", {"holder": ""}, "error"),
    ("short_cvc", {"cvc": "12"}, "error"),

])
def test_purchase(browser, base_url, mode, case, changes, expected):
    data = {
        "number": "4444 4444 4444 4441",
        "month": "12",
        "year": f"{(date.today().year + 1) % 100:02d}",
        "holder": "Ivan Ivanov",
        "cvc": "123",
    }
    data.update(changes)
    page = PurchasePage(browser)
    page.open(base_url, mode)
    page.fill(**data)
    page.submit()
    messages = page.result()
    print(f"Browser: {browser.capabilities.get('browserVersion')}")
    success = any("успешно" in message.lower() or "одобрил" in message.lower()
                  for message in messages)
    if expected == "success":
        assert success, messages
    else:
        assert not success, messages
        assert any("ошибка" in m.lower() or "отказал" in m.lower()
                   or "неверно" in m.lower() or "неверный" in m.lower()
                   or "истёк" in m.lower() or "обязательно" in m.lower()
                   for m in messages), messages
