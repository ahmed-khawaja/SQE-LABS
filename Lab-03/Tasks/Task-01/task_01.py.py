from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")

first_name_field = driver.find_element(By.ID, "firstName")
first_name_field.send_keys("Ahmed")

last_name_field = driver.find_element(By.ID, "lastName")
last_name_field.send_keys("Khawaja")

user_email = driver.find_element(By.ID, "userEmail")
user_email.send_keys("ahmedkhawaja09@gmail.com")

gender_radio = driver.find_element(By.ID, "gender-radio-1")
driver.find_element(By.XPATH, "//label[@for='gender-radio-1']").click()

mobile_number = driver.find_element(By.ID, "userNumber")
mobile_number.send_keys("03132836574")

print("First Name:", first_name_field.get_attribute("value"))
print("Last Name:", last_name_field.get_attribute("value"))
print("Email:", user_email.get_attribute("value"))
print("Mobile Number:", mobile_number.get_attribute("value"))
print("Gender Selected:", gender_radio.is_selected())

time.sleep(3)
driver.quit()