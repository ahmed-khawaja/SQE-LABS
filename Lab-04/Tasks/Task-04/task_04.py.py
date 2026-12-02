from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")
time.sleep(2)

driver.find_element(By.ID, "confirmButton").click()

alert = driver.switch_to.alert
print("Confirmation Alert:", alert.text)
alert.accept()
time.sleep(1)

accept_result = driver.find_element(By.ID, "confirmResult").text
print("The Accept Result is:", accept_result)
time.sleep(1)

driver.find_element(By.ID, "confirmButton").click()

alert = driver.switch_to.alert
print("Confirmation Alert:", alert.text)
alert.dismiss()
time.sleep(1)

dismiss_result = driver.find_element(By.ID, "confirmResult").text
print("THe Dismiss Result is:", dismiss_result)

driver.quit()