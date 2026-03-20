# Automation use for use multiple filters for choose packages
#Home page > Click filters > View packages using filter 
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver= webdriver.Chrome()

driver.get("https://www.tranzyt.co/")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

# wait.until(EC.element_to_be_clickable((By.XPATH,"//img[contains(@src,'F4.png')]"))).click() #  family
# wait.until(EC.element_to_be_clickable((By.XPATH,"//button[.//img[contains(@src,'Frame_2147223650.png')]]"))).click() #honeymoon
wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Friends']"))).click() #friends

# wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Solo']"))).click() #solo

driver.save_screenshot("success_click.png")

time.sleep(2)