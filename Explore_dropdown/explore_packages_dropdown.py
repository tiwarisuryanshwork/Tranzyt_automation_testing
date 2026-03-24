#Automation use for navigate packages use country inside the explore section present in navbar
from selenium.webdriver.support import expected_conditions as EC

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://www.tranzyt.co/")
driver.maximize_window()
wait = WebDriverWait(driver, 10)

wait.until(EC.element_to_be_clickable((By.XPATH,"//p[text()='Explore']"))).click() #Click on Explore present in the navbar
wait.until(EC.element_to_be_clickable((By.XPATH,"//li//p[text()='Vietnam']"))).click() # select country for packages

driver.save_screenshot("explore.png")

wait.until(EC.element_to_be_clickable((By.XPATH,"//h3[contains(text(),'Escape to Vietnam')]"))).click() # click on packages which you want
driver.execute_script("window.scrollBy(0, 800)")

driver.save_screenshot("Navigate_package_.png")
wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(text(),'Book Now')]"))).click() # navigate  to package details page and and click on book now

wait.until(EC.element_to_be_clickable((By.XPATH,"//input[@placeholder='Enter your phone number']"))).send_keys("8840342341") # send login credential if you are not login

driver.save_screenshot("login_for_booking.png")
wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(text(),'Send OTP')]"))).click() # click on send otp


