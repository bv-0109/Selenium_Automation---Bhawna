import time

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from browser import create_driver


def google_search():

    driver = create_driver()

    try:
        # Open Google
        driver.get("https://www.google.com")

        print("Google opened successfully.")

        time.sleep(2)

        # Locate search box using NAME locator
        search_box = driver.find_element(By.NAME, "q")

        # Search query
        search_box.send_keys("OpenCV Python")

        time.sleep(1)

        # Press Enter
        search_box.send_keys(Keys.RETURN)

        print("Search completed.")

        time.sleep(3)

        # Refresh page
        driver.refresh()

        print("Page refreshed.")

        time.sleep(2)

        # Print page title
        print("Page Title:", driver.title)

        # Save Screenshot
        driver.save_screenshot("screenshots/google_search.png")

        print("Screenshot saved successfully.")

    finally:
        driver.quit()