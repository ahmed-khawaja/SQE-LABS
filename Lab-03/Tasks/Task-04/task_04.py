from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/select-menu")

time.sleep(2)

menu = driver.find_element(By.ID, "oldSelectMenu")
select = Select(menu)

select.select_by_visible_text("Green")
print("The option we have selected are:", select.first_selected_option.text)

select.select_by_index(2)
print("The option we have selected are:", select.first_selected_option.text)

select.select_by_value("4")
print("The option we have eelected are:", select.first_selected_option.text)

time.sleep(2)
driver.quit()