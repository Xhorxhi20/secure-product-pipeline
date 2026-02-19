from scraping.scraper import BookScraper


def main():
    scraper = BookScraper()

    html = scraper.fetch_page(scraper.BASE_URL)

    if html:
        books = scraper.parse_books(html)
        print(f"Total books found: {len(books)}")

        for book in books[:5]:
            print(book)


if __name__ == "__main__":
    main()
