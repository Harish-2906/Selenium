from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

driver.maximize_window()

driver.get("https://www.lambdatest.com/selenium-playground/simple-form-demo")

wait = WebDriverWait(driver, 10)

message = wait.until(
    EC.visibility_of_element_located((By.ID, "user-message"))
)

message.send_keys("Explicit Wait Example")

driver.find_element(By.ID, "showInput").click()

result = wait.until(
    EC.visibility_of_element_located((By.ID, "message"))
)

print(result.text)

driver.quit()