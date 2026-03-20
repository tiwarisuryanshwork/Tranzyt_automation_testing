#Automation use for Search countries and navigate the packages
import time
from selenium.webdriver.support import expected_conditions as EC

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://www.tranzyt.co/")
driver.maximize_window()
wait = WebDriverWait(driver, 10)

driver.find_element(By.XPATH,"//input[@placeholder='Search destination, place, city...']").click()
driver.find_element(By.XPATH,"//input[@placeholder='Search destinations, cities, or experiences']").send_keys("Vietnam")
wait.until(
    EC.element_to_be_clickable((By.XPATH, "//button[.//img[@alt='Vietnam']]"))
).click()

# wait.until(
#     EC.element_to_be_clickable((By.XPATH, "//button[.//img[@alt='Thailand']]"))
# ).click()

# wait.until(
#     EC.element_to_be_clickable((By.XPATH, "//button[.//img[@alt='UAE']]"))
# ).click()

# wait.until(
#     EC.element_to_be_clickable((By.XPATH, "//button[.//img[@alt='Indonesia']]"))
# ).click()

# wait.until(
#     EC.element_to_be_clickable((By.XPATH, "//button[.//img[@alt='Malaysia']]"))
# ).click()
driver.implicitly_wait(3)
driver.save_screenshot("success.png")

time.sleep(3)