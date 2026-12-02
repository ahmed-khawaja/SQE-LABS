from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://registerbusiness.easypaisa.com.pk/login/")

text_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")

print("Total text inputs found:", len(text_inputs))

for input_elements in text_inputs:
    print("ID:", input_elements.get_attribute("id"))
    print("Name:", input_elements.get_attribute("name"))

driver.quit()