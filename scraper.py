import requests
import sys
from bs4 import BeautifulSoup
import csv


try:
    response = requests.get("http://books.toscrape.com/")
    response.raise_for_status()
    html = response.text

    soup = BeautifulSoup(html, "html.parser")

    all_cards = soup.select("article.product_pod")
    rows = []
   

    for card in all_cards:
        title_tag = card.select_one("h3 a")
        price_tag = card.select_one("div.product_price p.price_color")
        availability_tag = card.select_one("div.product_price p.instock.availability")

        title_value = title_tag["title"]  # get the full book title from the 'title' attribute
        price_value = price_tag.get_text(strip=True).lstrip("Â£")  # remove £ sign
        availability_value = availability_tag.get_text(strip=True)  # clean whitespace

        # Create a dict for this book
        book_data = {
            "title": title_value,
            "price": float(price_value),  # convert price to number
            "availability": availability_value
        }

        rows.append(book_data)
    
    print(rows)

    with open("books.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["title", "price", "availability"])
        writer.writeheader()
        writer.writerows(rows)

    print("CSV saved as books.csv")



   
    #prices_tags = soup.select("article.product_pod div.product_price p.price_color")
    #prices = []
   # for i in prices_tags:
     #   prices.append(i.get_text().replace("Â£", "")) 
   # print(prices)

   # avail_tags = soup.select("article.product_pod div.product_price p.instock.availability")
    #avail = []
   # for i in avail_tags:
    #    avail.append(i.get_text(strip=True))
    #print(avail)



except requests.RequestException as e:
    sys.exit(f"Network error: {e}")



   


