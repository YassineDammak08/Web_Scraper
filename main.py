URL= "https://books.toscrape.com/"

import requests

response = requests.get(URL)
html = response.text
print(response.status_code)
print(html)