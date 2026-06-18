import requests
from bs4 import BeautifulSoup

Base_URL = "https://books.toscrape.com"

response =requests.get(Base_URL)

soup = BeautifulSoup(response.text,"html.parser")
books = soup.find_all("article")

for book in books:
    title = book.h3.a['title']
    img = book.find("img")['src']
    price = book.find("p",class_="price_color").text
    rating = book.find("p",class_="star-rating")['class'][1]
    print(f"Title : {title}")
    print(f"Image : {img}")
    print(f"Price : {price}")
    print(f"Rating : {rating}")
