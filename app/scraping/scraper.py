import requests
from bs4 import BeautifulSoup


class BookScraper:
    """
    Responsible for scraping product data from Books to Scrape website.
    """

    BASE_URL = "https://books.toscrape.com/"

    def __init__(self, timeout=10):
        self.timeout = timeout
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        }

    def fetch_page(self, url):
        """
        Fetch HTML content from a given URL.
        """
        try:
            response = requests.get(
                url,
                headers=self.headers,
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.text
        except requests.RequestException as e:
            print(f"Error fetching page: {e}")
            return None
    def parse_books(self, html_content):
        """
        Parse book data from HTML content.
        """
        soup = BeautifulSoup(html_content, "html.parser")
        books = []

        for article in soup.find_all("article", class_="product_pod"):
            title = article.h3.a["title"]
            price = article.find("p", class_="price_color").text
            availability = article.find("p", class_="instock availability").text.strip()
            rating = article.find("p", class_="star-rating")["class"][1]

            books.append({
                "title": title,
                "price": price,
                "availability": availability,
                "rating": rating
            })

        return books

