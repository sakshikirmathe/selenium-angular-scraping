from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from datetime import datetime
import time
from dotenv import load_dotenv
import os

load_dotenv()

email = os.getenv("CAMS_EMAIL")
password = os.getenv("CAMS_PASSWORD")

# --------------------------------------------------
# START DRIVER
# --------------------------------------------------

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 20)

driver.maximize_window()

driver.get("https://www.camsonline.com/Investors/Statements/Consolidated-Account-Statement")

# --------------------------------------------------
# HANDLE DISCLAIMER POPUP
# --------------------------------------------------

print("Checking for disclaimer popup...")

popup = driver.find_elements(By.XPATH, "//mat-radio-button[@value='ACCEPT']")

if popup:
    print("Popup detected")

    accept_radio = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//mat-radio-button[@value='ACCEPT']//span[@class='mat-radio-container']")
        )
    )

    accept_radio.click()
    time.sleep(1)

    proceed_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//input[@value='PROCEED']"))
    )

    proceed_button.click()

    print("Popup accepted")
    time.sleep(2)

else:
    print("Popup not present")

# --------------------------------------------------
# SELECT DETAILED STATEMENT
# --------------------------------------------------

print("Selecting Detailed Statement")

detailed_radio = wait.until(
    EC.element_to_be_clickable((By.ID, "mat-radio-3-input"))
)

driver.execute_script("arguments[0].click();", detailed_radio)

time.sleep(2)

# --------------------------------------------------
# SELECT SPECIFIC PERIOD
# --------------------------------------------------

print("Selecting Specific Period")

specific_period = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//mat-radio-button[.//span[contains(text(),'Specific Period')]]//span[@class='mat-radio-container']")
    )
)
driver.execute_script("arguments[0].click();", specific_period)

time.sleep(2)

# --------------------------------------------------
# ENTER FROM DATE
# --------------------------------------------------

print("Entering From Date")

from_date = "02-Apr-2025"

from_date_field = wait.until(
    EC.presence_of_element_located((By.ID, "fromDate_new"))
)

driver.execute_script("""
arguments[0].removeAttribute('readonly');
arguments[0].value = arguments[1];
arguments[0].dispatchEvent(new Event('input'));
arguments[0].dispatchEvent(new Event('change'));
""", from_date_field, from_date)

time.sleep(2)

# --------------------------------------------------
# ENTER TO DATE
# --------------------------------------------------

print("Entering To Date")

to_date = datetime.today().strftime("%d-%b-%Y")

to_date_field = wait.until(
    EC.presence_of_element_located((By.ID, "to-date-input"))
)

driver.execute_script("""
arguments[0].removeAttribute('readonly');
arguments[0].value = arguments[1];
arguments[0].dispatchEvent(new Event('input'));
arguments[0].dispatchEvent(new Event('change'));
""", to_date_field, to_date)

time.sleep(2)

# --------------------------------------------------
# SELECT FOLIO OPTION (ULTRA SAFE)
# --------------------------------------------------

print("Selecting Folio Option")

folio_option = wait.until(
    EC.presence_of_element_located(
        (By.XPATH, "//mat-radio-button[@value='YT']//span[@class='mat-radio-container']")
    )
)

driver.execute_script("arguments[0].scrollIntoView(true);", folio_option)
time.sleep(1)

driver.execute_script("arguments[0].click();", folio_option)

time.sleep(2)

# --------------------------------------------------
# ENTER EMAIL (FIXED)
# --------------------------------------------------

print("Typing Email")

email = "nilesh@comtekbizsoft.com"

email_field = wait.until(
    EC.presence_of_element_located((By.XPATH, "//input[@formcontrolname='email_id']"))
)

# Scroll into view
driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", email_field)
time.sleep(1)

# Use JS click instead of normal click
driver.execute_script("arguments[0].click();", email_field)
time.sleep(0.5)

# Clear properly
email_field.send_keys(Keys.CONTROL + "a")
email_field.send_keys(Keys.DELETE)

# Type normally (no loop needed)
email_field.send_keys(email)

time.sleep(1)

# --------------------------------------------------
# PASSWORD (FIXED - NO CLICK)
# --------------------------------------------------

print("Typing Password")

password = "Comtek@1234"

password_field = wait.until(
    EC.presence_of_element_located((By.XPATH, "//input[@formcontrolname='password']"))
)

# Scroll properly to center (VERY IMPORTANT)
driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", password_field)
time.sleep(1)

# Focus using JS instead of click
driver.execute_script("arguments[0].focus();", password_field)

# Clear safely
password_field.send_keys(Keys.CONTROL + "a")
password_field.send_keys(Keys.DELETE)

# Type directly
password_field.send_keys(password)

time.sleep(1)

# --------------------------------------------------
# CONFIRM PASSWORD (FIXED)
# --------------------------------------------------

print("Typing Confirm Password")

confirm_password = wait.until(
    EC.presence_of_element_located((By.XPATH, "(//input[@type='password'])[2]"))
)

driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", confirm_password)
time.sleep(1)

driver.execute_script("arguments[0].focus();", confirm_password)

confirm_password.send_keys(Keys.CONTROL + "a")
confirm_password.send_keys(Keys.DELETE)
confirm_password.send_keys(password)

time.sleep(2)

# --------------------------------------------------
# FORM COMPLETED
# --------------------------------------------------

print("Form filled successfully")
print("Submit intentionally NOT clicked")

# --------------------------------------------------
# KEEP BROWSER OPEN
# --------------------------------------------------

input("Press ENTER to close browser...")

driver.quit()