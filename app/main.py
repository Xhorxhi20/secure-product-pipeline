from scraping.scraper import BookScraper
from processing.processor import BookProcessor


def main():
    scraper = BookScraper()

    html = scraper.fetch_page(scraper.BASE_URL)

    if html:
        books = scraper.parse_books(html)

        processor = BookProcessor()
        processed_books = processor.process_books(books)

        print(f"Total processed books: {len(processed_books)}")

        for book in processed_books[:5]:
            print(book)


if __name__ == "__main__":
    main()
