from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.maximize_window()

driver.get("https://www.lambdatest.com/selenium-playground/window-popup-modal-demo")

parent = driver.current_window_handle

driver.find_element(By.LINK_TEXT, "Follow On Twitter").click()

time.sleep(3)

windows = driver.window_handles

for window in windows:
    driver.switch_to.window(window)
    print(driver.title)

driver.switch_to.window(parent)

print("Back to Parent :", driver.title)

driver.quit()