import requests

# url = "https://quotes.toscrape.com/"
# response = requests.get(url)

# print(response.status_code)
# print(response.text[:500])

from bs4 import BeautifulSoup

# html = """
# <html><body>
# <h1>Welcome</h>
# <p>This is a test paragraph.</p>
# </body></html>
# """

# soup = BeautifulSoup(html, "html.parser")

# print(soup.h1.text)           # Output: Welcome
# print(soup.p.text)           # Output: This is a test paragraph

# import requests
# from bs4 import BeautifulSoup

# url = "https://quotes.toscrape.com/"
# response = requests.get(url)

# soup = BeautifulSoup(response.text, "html.parser")

# quotes = soup.find_all("span", class_="text")
# authors = soup.find_all("small", class_="author")

# for quote, author in zip(quotes, authors):
#     print(f"{author.text} said: {quote.text}")

# import requests

# url = "https://books.toscrape.com/"
# response = requests.get(url)

# soup = BeautifulSoup(response.text, "html.parser")

# books = soup.find_all("article", class_="product_pod")

# for book in books:
#     title = book.h3.a["title"]
#     price = book.find("p", class_="price_color").text
#     print(f"{title} -{price}")

# url = "https://www.w3schools.com/html/html_tables.asp"
# response = requests.get(url)
# soup = BeautifulSoup(response.text, "html.parser")

# table = soup.find("table", id="customers")
# rows = table.find_all("tr")

# for row in rows:
#     cells = row.find_all(["th","td"])
#     data = [cell.text.strip() for cell in cells]
#     print(data)

# import csv

# url = "https://quotes.toscrape.com/"
# response = requests.get(url)
# soup = BeautifulSoup(response.text,"html.parser")

# quotes = soup.find_all("span", class_="text")
# authors = soup.find_all("small", clas_="author")

# with open("quotes.csv","w",newline="",encoding="utf-8") as file:
#     writer = csv.writer(file)
#     writer.writerow(["Quote","Author"])
#     for quote, author in zip(quotes, authors):
#         writer.writerow([quote.text, author.text])

# print("Quotes saved to quotes.csv")