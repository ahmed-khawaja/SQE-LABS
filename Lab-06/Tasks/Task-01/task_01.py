from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.maximize_window()

driver.get("https://www.youtube.com")
time.sleep(2)
driver.save_screenshot("youtube.png")
print("Youtube screenshot saved")

driver.get("https://www.netflix.com")
time.sleep(2)
driver.save_screenshot("netflix.png")
print("Netflix screenshot saved")

driver.get("https://www.wikipedia.org")
time.sleep(2)
driver.save_screenshot("wikipedia.png")
print("Wikipedia screenshot saved")

driver.quit()