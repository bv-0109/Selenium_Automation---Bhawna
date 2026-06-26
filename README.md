# Selenium Web Automation Mini Project

## Project Description

This mini project demonstrates web browser automation using Selenium WebDriver with Python. The application automates browser actions such as opening web pages, performing searches, locating web elements, extracting data, refreshing pages, clicking elements, and taking screenshots.

The project has been developed as part of a Python Automation/Selenium practical assignment.

---

## Objectives

- Create a Chrome WebDriver instance
- Open web pages using Selenium
- Maximize the browser window
- Locate web elements using different locators
- Perform automated searches
- Click buttons and links
- Handle page loading using time.sleep()
- Refresh web pages
- Extract multiple web elements
- Display extracted data in the terminal
- Capture screenshots
- Close the browser safely

---

## Technologies Used

- Python 3.x
- Selenium WebDriver
- WebDriver Manager

---

## Project Structure

```
Selenium_Web_Automation/
│
├── main.py
├── browser.py
├── google_search.py
├── amazon_search.py
├── requirements.txt
├── README.md
│
└── screenshots/
```

---

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

or

```bash
pip install selenium webdriver-manager
```

---

## How to Run

Open the project folder in Visual Studio Code.

Run the following command:

```bash
python main.py
```

The program displays the following menu:

```
==============================
 Selenium Web Automation
==============================

1. Google Search
2. Amazon Search
3. Exit
```

Choose the desired option to perform browser automation.

---

## Features

### Google Automation

- Open Google
- Maximize browser window
- Search using Selenium
- Refresh page
- Display page title
- Save screenshot
- Close browser

### Amazon Automation

- Open Amazon
- Search for a product
- Extract multiple product titles
- Demonstrate different Selenium locators
- Click product
- Save screenshot
- Close browser

---

## Selenium Locators Used

- By.NAME
- By.CLASS_NAME
- By.LINK_TEXT
- By.XPATH

---

## Selenium Methods Used

- webdriver.Chrome()
- driver.get()
- driver.maximize_window()
- find_element()
- find_elements()
- send_keys()
- click()
- refresh()
- save_screenshot()
- quit()

---

## Expected Output

Running the program will:

- Launch Google Chrome
- Open Google or Amazon
- Perform automated searches
- Locate webpage elements
- Click links or products
- Refresh webpages
- Display extracted information in the terminal
- Save screenshots inside the screenshots folder
- Close the browser successfully

---

## Applications

- Web Automation
- Automated Testing
- Data Extraction
- Form Filling
- Web Scraping
- Browser Automation

---
