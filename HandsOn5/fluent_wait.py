from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

driver.maximize_window()

driver.get("https://www.lambdatest.com/selenium-playground/simple-form-demo")

# Fluent Wait (WebDriverWait with polling)
wait = WebDriverWait(
    driver,
    timeout=20,
    poll_frequency=1
)

# Wait until textbox is clickable
textbox = wait.until(
    EC.element_to_be_clickable((By.ID, "user-message"))
)

textbox.clear()
textbox.send_keys("Fluent Wait Example")

# Click the button
driver.find_element(By.ID, "showInput").click()

# Wait until the output text appears
result = wait.until(
    EC.visibility_of_element_located((By.ID, "message"))
)

print("Displayed Message:", result.text)

# Save screenshot
driver.save_screenshot("screenshots/fluent_wait_output.png")
print("Screenshot saved successfully!")

# Keep browser open until you press Enter
input("Press Enter to close the browser...")

driver.quit()