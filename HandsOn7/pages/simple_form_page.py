from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SimpleFormPage:

    URL = "https://www.lambdatest.com/selenium-playground/simple-form-demo"

    MESSAGE = (By.ID, "user-message")
    BUTTON = (By.ID, "showInput")
    OUTPUT = (By.ID, "message")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.URL)

    def enter_message(self, text):
        box = self.wait.until(
            EC.visibility_of_element_located(self.MESSAGE)
        )
        box.clear()
        box.send_keys(text)

    def click_button(self):
        self.driver.find_element(*self.BUTTON).click()

    def get_output(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.OUTPUT)
        ).text