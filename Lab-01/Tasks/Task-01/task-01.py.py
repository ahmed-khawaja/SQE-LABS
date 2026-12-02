from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.youtube.com")
print("Title:", driver.title)
print("Current URL: ", driver.current_url)
print()
time.sleep(2)

driver.get("https://www.netflix.com")
print("Title:", driver.title)
print("Current URL: ", driver.current_url)
print()
time.sleep(2)

driver.get("https://www.wikipedia.org")
print("Title:", driver.title)
print("Current URL: ", driver.current_url)
print()
time.sleep(2)

driver.back()
print("After Back: ", driver.title)
print()
time.sleep(2)

driver.back()
print("After Back: ", driver.title)
print()
time.sleep(2)

driver.forward()
print("After Forward:", driver.title)
print()
time.sleep(2)

driver.quit()