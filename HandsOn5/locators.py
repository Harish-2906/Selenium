from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

driver.maximize_window()

driver.get("https://www.lambdatest.com/selenium-playground/simple-form-demo")

wait = WebDriverWait(driver, 10)

# Locate textbox using ID
textbox = wait.until(
    EC.visibility_of_element_located((By.ID, "user-message"))
)

textbox.clear()
textbox.send_keys("Hello Selenium!")

# Locate button using CSS Selector
driver.find_element(By.CSS_SELECTOR, "#showInput").click()

# Wait for output
output = wait.until(
    EC.visibility_of_element_located((By.ID, "message"))
)

print("Displayed Message:", output.text)

# Locate page title using Tag Name
title = driver.find_element(By.TAG_NAME, "h1")
print("Heading:", title.text)

# Locate body using Tag Name
body = driver.find_element(By.TAG_NAME, "body")
print("Body tag:", body.tag_name)

input("Press Enter to close the browser...")
driver.quit()