import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

all_books = []

print("Starting Web Scraping...\n")

# Loop through all 50 pages
for page in range(1, 51):

    print(f"Scraping Page {page}...")

    url = BASE_URL.format(page)

    response = requests.get(url)

    if response.status_code != 200:
        print(f"Failed to access Page {page}")
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:

        title = book.h3.a["title"]

        price = book.find("p", class_="price_color").text.strip()

        availability = (
            book.find("p", class_="instock availability")
            .text.strip()
            .replace("\n", "")
        )

        rating = book.find("p", class_="star-rating")["class"][1]

        product_link = (
            "https://books.toscrape.com/catalogue/"
            + book.h3.a["href"]
        )

        all_books.append({
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating,
            "Product URL": product_link
        })

    # Small delay to be polite to the server
    time.sleep(0.5)

# Create DataFrame
df = pd.DataFrame(all_books)

# Save CSV
df.to_csv("books_dataset.csv", index=False)

print("\n========================================")
print("Web Scraping Completed Successfully!")
print("========================================")
print(f"Total Books Scraped : {len(df)}")
print("Dataset Saved As    : books_dataset.csv")
print("========================================\n")

print(df.head())