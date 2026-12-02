from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/dynamic-properties")

driver.maximize_window()

driver.implicitly_wait(10)

start_time = time.time()

element1 = driver.find_element(By.ID, "visibleAfter")
end_time = time.time()

implicit_time = end_time - start_time
print("Implicit Wait Time:", implicit_time, "seconds")

wait = WebDriverWait(driver, 10)

start_time = time.time()

element2 = wait.until(EC.visibility_of_element_located((By.ID, "visibleAfter")))
end_time = time.time()

explicit_time = end_time - start_time
print("Explicit Wait Time:", explicit_time, "seconds")

driver.quit()