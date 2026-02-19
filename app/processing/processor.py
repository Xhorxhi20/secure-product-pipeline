class BookProcessor:
    """
    Responsible for cleaning and transforming scraped book data.
    """

    RATING_MAP = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }

    def clean_price(self, price_str):
        """
        Convert price string like '£51.77' to float 51.77
        """
        cleaned = price_str.replace("£", "").replace("Â", "")
        return float(cleaned)

    def convert_rating(self, rating_str):
        """
        Convert rating text to numeric value
        """
        return self.RATING_MAP.get(rating_str, 0)

    def process_books(self, books):
        """
        Process list of scraped books
        """
        processed = []

        for book in books:
            processed_book = {
                "title": book["title"],
                "price_gbp": self.clean_price(book["price"]),
                "availability": book["availability"],
                "rating": self.convert_rating(book["rating"])
            }

            processed.append(processed_book)

        return processed
