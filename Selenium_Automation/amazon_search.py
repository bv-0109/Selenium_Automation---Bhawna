import time

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from browser import create_driver


def amazon_search():

    driver = create_driver()

    try:
        # Open Amazon
        driver.get("https://www.amazon.in")

        print("Amazon opened successfully.")

        time.sleep(3)

        # Locate search box
        search_box = driver.find_element(By.ID, "twotabsearchtextbox")

        # Search product
        search_box.send_keys("Laptop")
        search_box.send_keys(Keys.RETURN)

        print("Search completed.")

        time.sleep(3)

        # Refresh page
        driver.refresh()

        print("Page refreshed.")

        time.sleep(3)

        # Extract products using CLASS_NAME
        products = driver.find_elements(By.CLASS_NAME, "a-size-medium")

        print("\nTop Products:\n")

        count = 0

        for product in products:

            title = product.text.strip()

            if title:
                print(title)
                count += 1

            if count == 10:
                break

        # Demonstrate LINK_TEXT locator
        try:
            driver.find_element(By.LINK_TEXT, "Today's Deals")
            print("\nLINK_TEXT locator demonstrated successfully.")
        except:
            print("\nToday's Deals link not found.")

        # Click first product using XPATH
        try:
            first_product = driver.find_element(By.XPATH, "(//h2)[1]")
            first_product.click()
            print("First product clicked.")
        except:
            print("Unable to click first product.")

        # Save screenshot
        driver.save_screenshot("screenshots/amazon_search.png")

        print("Screenshot saved successfully.")

        time.sleep(5)

    finally:
        driver.quit()