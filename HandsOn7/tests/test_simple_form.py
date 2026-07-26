from pages.simple_form_page import SimpleFormPage


def test_simple_form(driver):

    page = SimpleFormPage(driver)

    page.open()

    page.enter_message("POM Framework")

    page.click_button()

    assert page.get_output() == "POM Framework"

    driver.save_screenshot("screenshots/simple_form.png")