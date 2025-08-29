import os
import random
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

# ------------------------------------------------------- #
from config import *
# ------------------------------------------------------- #

# INITIALIZING DRIVER FOR HEADLESS OPERATION
def driver_initialize(headless=True):
    options = Options()
    if headless:
        options.add_argument("--headless")
    driver = webdriver.Firefox(options=options)
    driver.implicitly_wait(5)
    driver.maximize_window()
    return driver

# SETTING UP THE OUTPUT STORAGE BEFORE EXECUTION
def setup_output():
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    screenshot_dir = os.path.join(os.getcwd(), f"screenshots-{timestamp}")
    os.makedirs(screenshot_dir, exist_ok=True)
    log_file = f"execution_log-{timestamp}.txt"
    return screenshot_dir, open(log_file,'w')

def log_and_print(file,message):
    timestamp = datetime.now().strftime("%H:%M:%S")
    message = f"{timestamp} || {message}"
    print(message)
    file.write(message+"\n")

def take_screenshot(driver, folder, name):
    path = os.path.join(folder,f"{name}.png")
    driver.save_full_page_screenshot(path)

# *-------------------TEST FLOW-------------------* #

def login(driver,log_file,screenshot_dir):
    USERNAME = random.choice(LOGIN_USERNAME)
    driver.get("https://www.saucedemo.com")
    driver.find_element(By.XPATH, USERNAME_FIELD).send_keys(USERNAME)
    driver.find_element(By.XPATH, PASSWORD_FIELD).send_keys(PASSWORD)
    take_screenshot(driver,screenshot_dir,"Login-Credentials")
    driver.find_element(By.XPATH,LOGIN_BUTTON).click()
    assert driver.current_url == TARGET_INVENTORY
    log_and_print(log_file,f"Logged In as: {USERNAME}")


def add_items_to_cart(driver,log_file):
    items = driver.find_elements(By.CLASS_NAME, ITEMS_CONTAINER_CLASS)
    for item in items:
        name = item.find_element(By.CLASS_NAME,ITEM_NAME_CLASS).text
        description = item.find_element(By.CLASS_NAME,ITEM_DESCRIPTION_CLASS).text
        price = item.find_element(By.CLASS_NAME,ITEMS_PRICE_CONTAINER_CLASS).text
        log_and_print(log_file,f"Added: {name} | {description} | {price}")
        item.find_element(By.CLASS_NAME, ADD_TO_CART_BTN).click()

def apply_sort(driver,log_file,screenshot_dir):
    select = Select(driver.find_element(By.XPATH, ITEMS_SORT_DD))
    choice = random.choice(SORT_OPTIONS_VALUES)
    select.select_by_value(choice)
    log_and_print(log_file,f"Sorted by value: {choice}")
    take_screenshot(driver,screenshot_dir,f"Sorted_{choice}")

def review_cart(driver,log_file):
    driver.find_element(By.XPATH,OPEN_CART).click()
    assert driver.current_url == TARGET_CART
    items = driver.find_elements(By.CLASS_NAME,CART_ITEMS_CLASS)
    for item in items:
        item_name = item.find_element(By.CLASS_NAME,ITEM_NAME_CLASS).text
        log_and_print(log_file,f"Reviewed: {item_name}")
    driver.find_element(By.XPATH,CART_CHECKOUT_BTN).click()

def checkout_initial(driver,log_file,screenshot_dir):
    assert driver.current_url == TARGET_CHECKOUT_STEP1
    log_and_print(log_file,"Landed on the Initial Checkout Page")
    driver.find_element(By.XPATH,FIRST_NAME_FIELD).send_keys(FIRST_NAME)
    driver.find_element(By.XPATH,LAST_NAME_FILED).send_keys(LAST_NAME)
    driver.find_element(By.XPATH, POSTAL_CODE_FIELD).send_keys(POSTAL_CODE)
    take_screenshot(driver,screenshot_dir,"Initial Checkout")
    driver.find_element(By.XPATH,CONTINUE).click()

def checkout_final(driver,log_file,screenshot_dir):
    assert driver.current_url == TARGET_CHECKOUT_STEP2
    log_and_print(log_file,"Landed on the Final Checkout Page")
    take_screenshot(driver,screenshot_dir,"Final Checkout")
    checkout_details = driver.find_element(By.CLASS_NAME,SUMMARY).text.replace("Cancel","").replace("Finish","")
    log_and_print(log_file,"------------ CHECKOUT SUMMARY ------------\n"+checkout_details)
    driver.find_element(By.XPATH, FINISH_BUTTON).click()

def successful_checkout(driver,log_file,screenshot_dir):
    assert driver.current_url == TARGET_COMPLETE
    log_and_print(log_file,"Checkout Successful")
    take_screenshot(driver,screenshot_dir,"Checkout Successful")

if __name__ == "__main__":
    driver = driver_initialize(headless=True)
    screenshot_dir, log_file = setup_output()

    try:
        login(driver,log_file, screenshot_dir)
        add_items_to_cart(driver,log_file)
        apply_sort(driver,log_file,screenshot_dir)
        review_cart(driver,log_file)
        checkout_initial(driver,log_file,screenshot_dir)
        checkout_final(driver,log_file,screenshot_dir)
        successful_checkout(driver,log_file,screenshot_dir)
    finally:
        log_file.close()
        driver.quit()