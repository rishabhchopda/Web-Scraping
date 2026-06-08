import requests
from bs4 import BeautifulSoup

n = float(input("\nEnter your budget: "))

def get_soup(url):
    user_agent = {"User-Agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36"}
    response = requests.get(url = url, headers = user_agent).text
    soup = BeautifulSoup(response , "lxml")
    return soup

def product_price(soup):
        price = soup.find("span" , {"class" : "a-price-whole"})
        if price is not None:
            return price.text
        else:
            return "Tag Not Found"
        
def compare(url, target_price):
        soup = get_soup(url)
        price_text = product_price(soup)

        if price_text is None:
            print("Price not found")
            return
        
        price_number = float(price_text.replace(",", ""))

        print("Current Price:", price_number)

        if price_number <= target_price:
            print("Price is within your Budget")
        else:
            print("Price is higher than your Budget")

url = "https://www.amazon.in/dp/B0FYGBSKFB?_encoding=UTF8&pf_rd_p=a3d65e56-c91c-4c56-8f87-f5ebdf0a4c6a&pf_rd_r=N6NQB491B34VF260PHR9&th=1"
compare(url,n)