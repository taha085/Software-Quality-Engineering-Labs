# Task 01 (Exercise 3) — Registration Form Basics
# Opens DemoQA practice form, fills in basic details, selects gender,
# verifies the entered values, saves a screenshot, and closes the browser.

import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# 1. Launch Chrome browser (eager mode avoids waiting on slow third-party ads)
options = webdriver.ChromeOptions()
options.page_load_strategy = "eager"
driver = webdriver.Chrome(options=options)
driver.maximize_window()

# 2. Navigate to the DemoQA practice form
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(5)

# 3. Locate and fill first name, last name, and email
first_name = driver.find_element(By.ID, "firstName")
first_name.clear()
first_name.send_keys("Muhammad")

last_name = driver.find_element(By.ID, "lastName")
last_name.clear()
last_name.send_keys("Taha")

email = driver.find_element(By.ID, "userEmail")
email.clear()
email.send_keys("tahazaidi085@example.com")

# 4. Select a gender option (click the label because the input is hidden)
male_label = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']")
driver.execute_script("arguments[0].scrollIntoView(true);", male_label)
male_label.click()

# 5. Enter mobile number
mobile = driver.find_element(By.ID, "userNumber")
mobile.clear()
mobile.send_keys("03362432195")

time.sleep(5)

# 6. Verify the entered values before closing
male_radio = driver.find_element(By.ID, "gender-radio-1")
print("First Name:", first_name.get_attribute("value"))
print("Last Name:", last_name.get_attribute("value"))
print("Email:", email.get_attribute("value"))
print("Gender (Male) selected:", male_radio.is_selected())
print("Mobile Number:", mobile.get_attribute("value"))

# 7. Save screenshot to Lab-03/Output/screenshots
screenshot_path = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "Output", "screenshots", "task01_registration_form.png")
)
driver.save_screenshot(screenshot_path)

# 8. Close the browser
driver.quit()
