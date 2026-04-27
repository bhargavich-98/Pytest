from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Initialize driver
driver = webdriver.Chrome()

try:
    # Open webpage
    base_url = "https://www.automationexercise.com/login"
    driver.get(base_url)
    driver.maximize_window()

    # Check page title
    title = driver.title
    print("Page Title:", title)
    assert "Automation Exercise" in title

    # Interact with UI elements
    driver.find_element(By.NAME, "name").send_keys("Thanvi")
    driver.find_element(By.CSS_SELECTOR, "input[data-qa='signup-email']").send_keys("thanuammu@gmail.com")
    driver.find_element(By.CSS_SELECTOR, "button[data-qa='signup-button']").click()
    time.sleep(3)
    print("Page Title:", driver.title)
    radio_button = driver.find_element(By.ID, "uniform-id_gender2")
    radio_button.click()
    password_field = driver.find_element(By.ID, "password")
    password_field.send_keys("password123")
    time.sleep(3)
    days = driver.find_element(By.XPATH, "//option[@value='28'][1]")
    days.click()
    time.sleep(3)
    months = driver.find_element(By.CSS_SELECTOR, "select[id='months'] option[value='9']")
    months.click()
    time.sleep(3)
    years = driver.find_element(By.CSS_SELECTOR, "select[id='years'] option[value='1998']")
    years.click()
    time.sleep(3)
    driver.execute_script("window.scrollBy(0, 100);") # Scrolls down 500 pixels
    newsletter_checkbox = driver.find_element(By.CSS_SELECTOR, "#newsletter")
    newsletter_checkbox.click()
    time.sleep(3)
    checkbox = driver.find_element(By.CSS_SELECTOR, "label[for='optin']")
    checkbox.click()
    time.sleep(3)
    print("Entered Account Information Successfully")
    first_name = driver.find_element(By.NAME, "first_name")
    first_name.send_keys("Bhargavi")
    last_name = driver.find_element(By.NAME, "last_name")
    last_name.send_keys("Srinivasa Rao")
    company = driver.find_element(By.NAME, "company")
    company.send_keys("Tech Company")
    address1 = driver.find_element(By.NAME, "address1")
    address1.send_keys("123 Main Street")
    address2 = driver.find_element(By.NAME, "address2")
    address2.send_keys("Apt 4B")
    driver.execute_script("window.scrollBy(0, 100);") # Scrolls down 500 pixels
    country = driver.find_element(By.CSS_SELECTOR, "select[id='country'] option[value='India']")
    country.click()
    time.sleep(3)
    state = driver.find_element(By.NAME, "state")
    state.send_keys("Karnataka")
    city = driver.find_element(By.NAME, "city")
    city.send_keys("Bangalore")
    zipcode = driver.find_element(By.NAME, "zipcode")
    zipcode.send_keys("560001")
    mobile_number = driver.find_element(By.NAME, "mobile_number")
    mobile_number.send_keys("9876543210")
    time.sleep(3)
    print("Entered Address Information Successfully")
    account_creation = driver.find_element(By.CSS_SELECTOR, "button[data-qa='create-account']")
    account_creation.click()
    time.sleep(3)
    message = driver.find_element(By.CSS_SELECTOR, "h2[data-qa='account-created']")
    print("Account Created Successfully:", message.text)
    time.sleep(3)
finally:
    # Close browser
    driver.quit()