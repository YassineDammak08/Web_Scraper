URL= "https://books.toscrape.com/"

import requests

response = requests.get(URL)
html = response.text
print(response.status_code)

from bs4 import BeautifulSoup
soup = BeautifulSoup(html, "lxml")
print(soup.title.get_text())

books = soup.select("article.product_pod")

for i  in range(len(books)) :
    title = books[i].select_one("h3 > a ")["title"]
    price = books[i].select_one(".price_color").get_text()
    print(f" {i} : {title} : {price[1:len(price)-1]}") 