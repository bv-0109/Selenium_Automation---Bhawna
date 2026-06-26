from browser import create_driver

driver = create_driver()

driver.get("https://www.google.com")

input("Press Enter to close...")

driver.quit()