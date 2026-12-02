from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/automation-practice-form")

checkbox = driver.find_element(By.ID, "hobbies-checkbox-1")

initial_state = checkbox.is_selected()
print("Initial State is:", initial_state)

checkbox.click()

new_state = checkbox.is_selected()
print("After First Click:", new_state)

checkbox.click()

final_state = checkbox.is_selected()
print("After Second Click:", final_state)

print("Returned to Original State:", final_state == initial_state)

time.sleep(2)

driver.quit()