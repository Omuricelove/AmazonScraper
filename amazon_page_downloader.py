from playwright.sync_api import sync_playwright
from urllib.parse import quote_plus

def download_amazon_product_page(query, page_from=1, page_to=3, export_location="."):
    
    query_encoded = quote_plus(query)

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=1000)
        #browser = playwright.firefox.launch(headless=False, slow_mo=1000)

        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36"
        )

        page = context.new_page()

        # visit homepage first
        page.goto("https://www.amazon.com")
        page.wait_for_load_state("domcontentloaded")

        for page_num in range(page_from, page_to + 1):
            url = f"https://www.amazon.com/s?k={query_encoded}&page={page_num}"
            print("Processing:", url)
            page.goto(url)
            page.wait_for_load_state("domcontentloaded")

            with open(f'{export_location}/{query}_{page_num}.html','w', encoding='utf-8') as f:
                f.write(page.content())


        browser.close()


if __name__ == "__main__":
    query = "meta quest 3"
    export_location = "./export"

    download_amazon_product_page(query=query, page_from=1, page_to=3, export_location=export_location)