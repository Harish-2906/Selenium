from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_single_checkbox(driver):

    driver.get("https://www.lambdatest.com/selenium-playground/checkbox-demo")

    wait = WebDriverWait(driver, 15)

    # Accept cookies if the popup appears
    try:
        cookie_btn = WebDriverWait(driver, 3).until(
            EC.element_to_be_clickable((By.ID, "CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll"))
        )
        cookie_btn.click()
    except:
        pass

    # Wait for the checkbox
    checkbox = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "input[type='checkbox']"))
    )

    checkbox.click()

    # Wait for the success message
    success = wait.until(
        EC.visibility_of_element_located((By.ID, "txtAge"))
    )

    print(success.text)

    assert "Success" in success.text

    driver.save_screenshot("screenshots/checkbox.png")