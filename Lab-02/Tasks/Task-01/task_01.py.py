from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://www.wikipedia.com")

element = driver.find_elements(By.TAG_NAME, 'a')

print("Total Number of links found:", len(element))
time.sleep(1)

driver.quit()