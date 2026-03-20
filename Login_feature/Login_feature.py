# Automation Use for login Feature

import time

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://www.tranzyt.co/")
driver.maximize_window()
driver.implicitly_wait(2)
wait = WebDriverWait(driver,10)
driver.find_element(By.XPATH,"//button[text()='Login']").click()
# driver.find_element(By.XPATH,"//p[text()='Customer']").click()
wait.until(EC.element_to_be_clickable((By.XPATH,"//p[text()='Customer']"))).click()

elements = driver.find_elements(By.XPATH, "//input[contains(@placeholder,'Mobile')]")

for el in elements:
    if el.is_displayed():
        mobile_input = el
        break

mobile_input.send_keys("8840340000")

send_otp_btn = wait.until(
    EC.presence_of_element_located((By.XPATH, "//button[normalize-space()='Send OTP']"))
)

driver.execute_script("arguments[0].click();", send_otp_btn)

driver.save_screenshot("success_click.png")