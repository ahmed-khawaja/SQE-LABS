from selenium import webdriver 
from selenium.webdriver.common.by import By

driver = webdriver. Chrome ()
driver.get("https://www.google.com")

logo = driver.find_element(By.CSS_SELECTOR, "svg[aria-label]")

logo.screenshot ("google_logo.png") 
print ("Elemenc screenshot saved. ")

driver.quit()