from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.maximize_window()

driver.get("https://www.lambdatest.com/selenium-playground")

os.makedirs("screenshots", exist_ok=True)

driver.save_screenshot("screenshots/homepage.png")

print("Screenshot saved successfully.")

driver.quit()