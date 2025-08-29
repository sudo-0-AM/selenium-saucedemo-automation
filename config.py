# LOGIN CREDENTIALS
LOGIN_USERNAME = ["standard_user","performance_glitch_user","error_user","visual_user"]
PASSWORD = "secret_sauce"

## PARAMETERS
# -----------------------------WEBSITE CHECK URLs--------------------------------- "
TARGET_INVENTORY = "https://www.saucedemo.com/inventory.html"
TARGET_CHECKOUT_COMPLETE = "https://www.saucedemo.com/checkout-complete.html"
TARGET_CART = "https://www.saucedemo.com/cart.html"
TARGET_CHECKOUT_STEP1 = "https://www.saucedemo.com/checkout-step-one.html"
TARGET_CHECKOUT_STEP2 = "https://www.saucedemo.com/checkout-step-two.html"
TARGET_COMPLETE = "https://www.saucedemo.com/checkout-complete.html"
# -----------------------------**************-------------------------------- "
FIRST_NAME = "Piyush"
LAST_NAME = "Yadav"
POSTAL_CODE = "226044"

# LOCATORS
# ------------------------------------------------------- #
## LOGIN PAGE
USERNAME_FIELD = "//input[@id='user-name']"
PASSWORD_FIELD = "//input[@id='password']"
LOGIN_BUTTON = "//input[@id='login-button']"
## INVENTORY PAGE
ITEMS_CONTAINER_CLASS = "inventory_item"
ITEM_NAME_CLASS = "inventory_item_name"
ITEM_DESCRIPTION_CLASS = "inventory_item_desc"
ITEMS_PRICE_CONTAINER_CLASS = "inventory_item_price"
ADD_TO_CART_BTN = "btn"
ITEMS_SORT_DD = "//select[@class='product_sort_container']"
SORT_OPTIONS_VALUES = ["az","za","lohi","hilo"]
OPEN_CART = "//a[@class='shopping_cart_link']"
## CART PAGE
CART_ITEMS_CLASS = "cart_item"
CART_CHECKOUT_BTN = "//button[@id='checkout']"
## CHECKOUT STEP ONE
FIRST_NAME_FIELD = "//input[@id='first-name']"
LAST_NAME_FILED = "//input[@id='last-name']"
POSTAL_CODE_FIELD = "//input[@id='postal-code']"
CONTINUE = "//input[@id='continue']"
## CHECKOUT STEP TWO
SUMMARY = "summary_info"
FINISH_BUTTON = "//button[@id='finish']"