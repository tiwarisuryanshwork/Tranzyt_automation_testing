#Automation use for explore packages according to themes

import time
from selenium.webdriver.support import expected_conditions as EC

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://www.tranzyt.co/")
driver.maximize_window()
wait = WebDriverWait(driver, 10)
driver.execute_script("window.scrollBy(0, 900)")

driver.save_screenshot("success_click.png")
wait.until(EC.element_to_be_clickable((By.XPATH, " //img[contains(@src,'packagetype-images')]"))).click()
driver.save_screenshot("success_navigate.png")

# wait.until(EC.element_to_be_clickable((By.XPATH, " //img[@alt='Sun, Sand & Sea 🏖️']"))).click()

# wait.until(EC.element_to_be_clickable((By.XPATH, " //img[@alt='Mountains & Mist 🏔️']"))).click()

# wait.until(EC.element_to_be_clickable((By.XPATH, " //img[@alt='Island Escapes 🌴']"))).click()

# wait.until(EC.element_to_be_clickable((By.XPATH, " //img[@alt='Nature & Serenity 🌿']"))).click()

# wait.until(EC.element_to_be_clickable((By.XPATH, " //img[@alt='Culture heritage🏛️']"))).click()