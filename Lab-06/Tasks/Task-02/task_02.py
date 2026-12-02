from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.netflix.com")

driver.maximize_window()

time.sleep(5)

header = driver.find_element(By.TAG_NAME, "header")

header.screenshot("netflix_header.png")
print("Netflix Header Screenshot Saved")

driver.quit()