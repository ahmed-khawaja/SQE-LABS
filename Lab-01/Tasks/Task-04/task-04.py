from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.python.org")
print("Title:", driver.title)
print("Current URL: ", driver.current_url)
time.sleep(2)

print()

driver.get("https://www.netflix.com")
print("Title:", driver.title)
print("Current URL: ", driver.current_url)
time.sleep(2)

print()

driver.back()

print("Title after back:", driver.title)
print()

driver.forward()

print("Title after Forward:", driver.title)
print()

driver.refresh()
print("Title after Refresh:", driver.title)

driver.quit()