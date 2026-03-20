
#Automation from home page to Package details page by Country page
# Home page > Country page > Click Explore packages > Select Package > Landed on package details page


import time

from flask.views import View
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.tranzyt.co/")
wait = WebDriverWait(driver, 10)
driver.execute_script("window.scrollBy(0, 800)")

wait.until(EC.element_to_be_clickable((By.XPATH,"//div[contains(text(),'Vietnam')]"))).click()
driver.find_element(By.XPATH,"//button[contains(text(),'Explore Packages')]").click()
try:
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'View Details')]"))).click()
    driver.save_screenshot("sucessfull.png")
    print("successfully landed ")
except:
    driver.save_screenshot("failed.png")
    print("opps failed")

# wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(text(),'View Details')]"))).click()
# driver.save_screenshot("sucessfull.png")
# print("sucessfull")
driver.save_screenshot("successfull_landed.png")

time.sleep(5)