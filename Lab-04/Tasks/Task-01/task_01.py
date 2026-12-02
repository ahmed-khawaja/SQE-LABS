from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")
time.sleep(2)

driver.find_element(By.ID, "alertButton").click()

alert = driver.switch_to.alert
print("Simple Alert:", alert.text)
alert.accept()
time.sleep(1)

driver.find_element(By.ID, "confirmButton").click()

alert = driver.switch_to.alert
print("Confirmation Alert:", alert.text)
alert.accept()
time.sleep(1)

driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
time.sleep(2)

button = driver.find_element(By.ID, "promtButton")
driver.execute_script("arguments[0].click();", button)

alert = driver.switch_to.alert
print("Prompt Alert:", alert.text)

alert.send_keys("Ahmed")
alert.accept()
time.sleep(1)

result = driver.find_element(By.ID, "promptResult").text
print("Prompt Result:", result)

driver.quit()