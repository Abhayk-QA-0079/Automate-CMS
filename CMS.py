from selenium import webdriver
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


driver = webdriver.Chrome()
driver.get("https://uatappcms.orderkey.com.au/admin/sites")
driver.maximize_window()


wait = WebDriverWait(driver, 15)


# Login step
wait.until(EC.presence_of_element_located((By.NAME, "email"))).send_keys("dev@thissolution.com")
wait.until(EC.presence_of_element_located((By.NAME, "password"))).send_keys("Rack@123")
wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Login')]"))).click()


time.sleep(2)
# Select flavor from dropdown
dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@role='combobox']")))
dropdown.click()
option = wait.until(EC.element_to_be_clickable((By.XPATH, "//li[contains(text(), 'CJ Sales uat')]")))
option.click()


# Confirm
confirm = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Confirm']")))
confirm.click()
time.sleep(5)


edit_button = wait.until(EC.element_to_be_clickable((
   By.XPATH, "//button//*[name()='svg' and @data-testid='EditTwoToneIcon']"
)))
edit_button.click()
time.sleep(3)


save_button = wait.until(EC.element_to_be_clickable((
   By.XPATH, "//button[normalize-space()='Save']"
)))
save_button.click()


time.sleep(5)


clock_icon_button = wait.until(EC.element_to_be_clickable((
   By.XPATH, "//button//*[name()='svg' and @data-testid='AccessTimeOutlinedIcon']"
)))
clock_icon_button.click()


# 2. Wait for 5 seconds
time.sleep(5)


# 3. Click the Save button
save_button = wait.until(EC.element_to_be_clickable((
   By.XPATH, "//button[normalize-space()='Save']"
)))
save_button.click()


try:
   success_message = wait.until(EC.visibility_of_element_located((
       By.XPATH, "//*[contains(text(), 'successfully') or contains(text(), 'updated')]"
   )))
   print("Site is working ✅")
except TimeoutException:
   print("Site not working ❌")


time.sleep(5)
banners_tab = wait.until(EC.element_to_be_clickable((
   By.XPATH, "//*[normalize-space()='Banners']"
)))
banners_tab.click()
time.sleep(3)
# 2. Click on first Edit button with EditTwoToneIcon under Banners section
edit_banner_button = wait.until(EC.element_to_be_clickable((
   By.XPATH, "//button//*[name()='svg' and @data-testid='EditTwoToneIcon']"
)))
edit_banner_button.click()


time.sleep(3)


# 4. Click on "Save Banner" button
save_banner_button = wait.until(EC.element_to_be_clickable((
   By.XPATH, "//button[normalize-space()='Save Banner']"
)))
save_banner_button.click()
time.sleep(3)
elements = WebDriverWait(driver, 5).until(
   lambda d: d.find_elements(By.XPATH, "//*[contains(text(), 'successfully') or contains(text(), 'Banner saved')]")
)


if elements:
   print("Banner saved successfully ✅")
else:
   print("❌ Banner not saved")


time.sleep(3)


# 1. Click on "Screen Savers" tab/button
screen_savers_tab = wait.until(EC.element_to_be_clickable((
   By.XPATH, "//*[normalize-space()='Screen Savers']"
)))
screen_savers_tab.click()


# 2. Click on first Edit button with EditTwoToneIcon under Screen Savers section
screen_edit_button = wait.until(EC.element_to_be_clickable((
   By.XPATH, "//button//*[name()='svg' and @data-testid='EditTwoToneIcon']"
)))
screen_edit_button.click()


# 3. Optional: wait if a form or modal opens
time.sleep(3)


# 3. Click the Save button
save_button = wait.until(EC.element_to_be_clickable((
   By.XPATH, "//button[normalize-space()='Save']"
)))
save_button.click()


time.sleep(3)


elements = WebDriverWait(driver, 5).until(
   lambda d: d.find_elements(By.XPATH, "//*[contains(text(), 'submitted') or contains(text(), 'successfully')]")
)


if elements:
   print("Screen Saver submitted successfully ✅")
else:
   print("❌ Screen Saver not submitted")


time.sleep(3)


# 1. Click on "Categories" tab/button
categories_tab = wait.until(EC.element_to_be_clickable((
   By.XPATH, "//*[normalize-space()='Categories']"
)))
categories_tab.click()


# 2. Click first Edit icon (EditTwoToneIcon)
first_edit_icon = wait.until(EC.element_to_be_clickable((
   By.XPATH, "(//button//*[name()='svg' and @data-testid='EditTwoToneIcon'])[1]"
)))
first_edit_icon.click()


# 3. Wait for form/modal (optional)
time.sleep(7)


submit_button = wait.until(EC.element_to_be_clickable((
   By.XPATH, "//button[@type='submit']"
)))
submit_button.click()


elements = WebDriverWait(driver, 5).until(
   lambda d: d.find_elements(By.XPATH, "//*[contains(text(), 'submitted') or contains(text(), 'successfully')]")
)


if elements:
   print("Category Working successfully ✅")
else:
   print("❌ Category not submitted")
# 5. Wait for 5 seconds
time.sleep(5)


# 6. Click second Edit icon (EditTwoToneIcon)
second_edit_icon = wait.until(EC.element_to_be_clickable((
   By.XPATH, "(//button//*[name()='svg' and @data-testid='EditTwoToneIcon'])[2]"
)))
second_edit_icon.click()


# 7. Wait for modal again (optional)
time.sleep(5)


submit_button2 = wait.until(EC.element_to_be_clickable((
   By.XPATH, "//button[@type='submit']"
)))
submit_button2.click()


time.sleep(5)


elements = WebDriverWait(driver, 5).until(
   lambda d: d.find_elements(By.XPATH, "//*[contains(text(), 'submitted') or contains(text(), 'successfully')]")
)


if elements:
   print("SubGroup Working successfully ✅")
else:
   print("❌subgroup not submitted")


time.sleep(5)


# 1. Click on "Menu Items" tab
menu_items_tab = wait.until(EC.element_to_be_clickable((
   By.XPATH, "//*[normalize-space()='Menu Items']"
)))
menu_items_tab.click()


# 2. Click the first Edit button (EditTwoToneIcon)
first_edit = wait.until(EC.element_to_be_clickable((
   By.XPATH, "(//button//*[name()='svg' and @data-testid='EditTwoToneIcon'])[1]"
)))
first_edit.click()


# 3. Wait for modal/form and then click Submit
time.sleep(3)
submit_button_1 = wait.until(EC.element_to_be_clickable((
   By.XPATH, "//button[@type='submit']"
)))
submit_button_1.click()
time.sleep(3)
# # 4. Click the "QuickCombo" radio button
# quick_combo_radio = wait.until(EC.element_to_be_clickable((
#     By.XPATH, "//input[@type='radio' and @value='quickCombo']"
# )))
# quick_combo_radio.click()
# time.sleep(3)
# # 5. Click the second Edit button (assumed next EditTwoToneIcon)
# second_edit = wait.until(EC.element_to_be_clickable((
#     By.XPATH, "(//button//*[name()='svg' and @data-testid='EditTwoToneIcon'])[2]"
# )))
# second_edit.click()
#
# # 6. Wait and then click Submit again
# time.sleep(3)
# submit_button_2 = wait.until(EC.element_to_be_clickable((
#     By.XPATH, "//button[@type='submit']"
# )))
# submit_button_2.click()




time.sleep(5)
driver.quit()



