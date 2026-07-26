from pages.checkbox_page import CheckboxPage


def test_checkbox(driver):

    page = CheckboxPage(driver)

    page.open()

    page.click_checkbox()

    driver.save_screenshot("screenshots/checkbox.png")