from scraping.scraper import BookScraper
from processing.processor import BookProcessor
from api.currency_service import CurrencyService
from security.encryption import EncryptionService
from storage.database import DatabaseService




def main():
    print("Program started")

    scraper = BookScraper()
    processor = BookProcessor()
    currency_service = CurrencyService()
    encryption_service = EncryptionService()
    database_service = DatabaseService()

    html = scraper.fetch_page(scraper.BASE_URL)

    print("HTML fetched:", html is not None)

    if html:
        books = scraper.parse_books(html)
        print("Books parsed:", len(books))

        processed_books = processor.process_books(books)
        print("Books processed:", len(processed_books))

        exchange_rate = currency_service.get_exchange_rate()
        print("Exchange rate:", exchange_rate)

        if exchange_rate:
            for book in processed_books:
                book["price_eur"] = round(book["price_gbp"] * exchange_rate, 2)
        else:
            print("Could not retrieve exchange rate. Skipping EUR conversion.")

        # Encrypt title
        for book in processed_books:
            encrypted_title = encryption_service.encrypt(book["title"])
            book["encrypted_title"] = encrypted_title

        # Save to database
        database_service.insert_books(processed_books)
        print("Books successfully saved to database.")

        print(f"Total processed books: {len(processed_books)}")

        for book in processed_books[:3]:
            print(book)

if __name__ == "__main__":
    main()
