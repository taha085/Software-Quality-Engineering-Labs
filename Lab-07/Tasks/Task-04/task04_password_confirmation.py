# Task 04 (Lab Task 21) — Password Confirmation Validation
# Opens the password confirmation form, enters mismatched passwords,
# submits the form, verifies the error message, and saves a screenshot.

import os
import time
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

try:
    form_url = Path(__file__).with_name("password_form.html").resolve().as_uri()
    driver.get(form_url)
    time.sleep(1)

    driver.find_element(By.ID, "fullName").send_keys("Muhammad Taha")
    driver.find_element(By.ID, "password").send_keys("Secret123")
    driver.find_element(By.ID, "confirmPassword").send_keys("Wrong456")

    driver.find_element(By.ID, "submitBtn").click()
    time.sleep(1)

    error_text = driver.find_element(By.ID, "errorMessage").text
    print("Displayed error:", error_text)
    assert "Passwords do not match!" in error_text, "Expected password mismatch error!"

    screenshot_path = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..", "Output", "screenshots", "task04_password_confirmation.png")
    )
    driver.save_screenshot(screenshot_path)
finally:
    driver.quit()
