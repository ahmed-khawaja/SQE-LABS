from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")
time.sleep(2)

driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(2)

button = driver.find_element(By.ID, "promtButton")
driver.execute_script("arguments[0].click();", button)

alert = driver.switch_to.alert
print("Prompt Message:", alert.text)

alert.send_keys("Ahmed Khawaja")
alert.accept()
time.sleep(1)

result = driver.find_element(By.ID, "promptResult").text
print("Result is:", result)

if "Ahmed Khawaja" in result:
    print("Name Verified: True")
else:
    print("Name Verified: False")

driver.quit()