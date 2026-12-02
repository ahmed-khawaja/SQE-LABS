from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.netflix.com")
time.sleep(1)

title_before_refresh = driver.title
print("Title:", title_before_refresh)

driver.refresh()

title_after_refresh = driver.title
print("Title:", title_after_refresh)

print()

if title_before_refresh == title_after_refresh:
    print("Titles are same.")
else:
    print("Titles are different.")

driver.quit()