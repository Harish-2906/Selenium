from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_simple_input(driver):

    driver.get("https://www.lambdatest.com/selenium-playground/simple-form-demo")

    wait = WebDriverWait(driver, 10)

    textbox = wait.until(
        EC.visibility_of_element_located((By.ID, "user-message"))
    )

    textbox.send_keys("Pytest Automation")

    driver.find_element(By.ID, "showInput").click()

    message = wait.until(
        EC.visibility_of_element_located((By.ID, "message"))
    )

    assert message.text == "Pytest Automation"

    driver.save_screenshot("screenshots/input_form.png")