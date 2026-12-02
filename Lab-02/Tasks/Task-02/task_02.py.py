from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://registerbusiness.easypaisa.com.pk/login/")
time.sleep(3)

username = driver.find_element(By.ID, "Username or Email")
print("Username found by ID")

username = driver.find_element(By.NAME, "Username")
print("Username found by NAME")

username = driver.find_element(By.XPATH, "//input[@name='Username']")
print("Username found by XPATH")

driver.quit()