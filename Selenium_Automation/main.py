from google_search import google_search
from amazon_search import amazon_search

while True:

    print("\n====================================")
    print(" Selenium Web Automation Project ")
    print("====================================")
    print("1. Google Search")
    print("2. Amazon Search")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        google_search()

    elif choice == "2":
        amazon_search()

    elif choice == "3":
        print("\nThank you for using Selenium Web Automation Project!")
        break

    else:
        print("\nInvalid Choice! Please try again.")