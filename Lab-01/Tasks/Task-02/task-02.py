from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.netflix.com")
time.sleep(1)

driver.get("https://www.youtube.com")
time.sleep(1)

driver.get("https://fiverr.com")
time.sleep(1)

driver.back()

driver.back()

print("After back:", driver.title)

driver.forward()
print()
print("After forward:", driver.title)

driver.quit()
