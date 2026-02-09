import csv
import argparse
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def scrape_books(pages):
    # Selenium auto driver (NO chromedriver needed)
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    driver.get("https://books.toscrape.com/")

    books_data = []

    for page in range(pages):
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "product_pod"))
        )

        books = driver.find_elements(By.CLASS_NAME, "product_pod")

        for book in books:
            title = book.find_element(By.TAG_NAME, "h3").text
            price = book.find_element(By.CLASS_NAME, "price_color").text
            availability = book.find_element(By.CLASS_NAME, "availability").text.strip()

            books_data.append([title, price, availability])

        # next page
        try:
            next_btn = driver.find_element(By.CLASS_NAME, "next")
            next_btn.click()
        except:
            break

    driver.quit()
    return books_data


def save_to_csv(data, filename):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Title", "Price", "Availability"])
        writer.writerows(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Book Price Scraper")
    parser.add_argument(
        "--pages",
        type=int,
        default=1,
        help="How many pages you want to scrape"
    )
    parser.add_argument(
        "--output",
        type=str,
        default="books.csv",
        help="Output CSV file name"
    )

    args = parser.parse_args()

    print("Scraping started...")
    books = scrape_books(args.pages)
    save_to_csv(books, args.output)
    print(f"Done! {len(books)} books saved to {args.output}")
