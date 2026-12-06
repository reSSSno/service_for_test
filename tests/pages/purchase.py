from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class PurchasePage:
    def __init__(self, browser):
        self.browser = browser
        self.wait = WebDriverWait(browser, 20)

    def open(self, url, mode):
        self.browser.get(url)
        selectors = {
            "Купить": "button.button:not(.button_view_extra)",
            "Купить в кредит": "button.button_view_extra:not(:has(.spin))",
        }
        self.wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, selectors[mode])
        )).click()

    def fill(self, number, month, year, holder, cvc):
        fields = {
            'input[placeholder="0000 0000 0000 0000"]': number,
            'input[placeholder="08"]': month,
            'input[placeholder="22"]': year,
            'input.input__control:not([placeholder])': holder,
            'input[placeholder="999"]': cvc,
        }
        for selector, value in fields.items():
            field = self.wait.until(EC.visibility_of_element_located(
                (By.CSS_SELECTOR, selector)
            ))
            field.send_keys(value)

    def submit(self):
        self.wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "button.button_view_extra:has(.spin)")
        )).click()

    def result(self):
        def messages(driver):
            elements = driver.find_elements(
                By.CSS_SELECTOR, ".notification, .input__sub"
            )
            return [e.text for e in elements if e.is_displayed() and e.text.strip()]
        return self.wait.until(messages)
