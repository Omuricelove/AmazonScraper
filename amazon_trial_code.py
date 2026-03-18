from playwright.sync_api import sync_playwright

def download_amazon_product_page(query, page_from=1, page_to=2, export_location="."):
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=1000)
        #browser = playwright.firefox.launch(headless=False, slow_mo=1000)
        page = browser.new_page()

        for page_num in range(page_from, page_to+1):
            print('process',f"https://www.amazon.com/s?k={query}&page={page_num}")
            page.goto(f"https://www.amazon.com/s?k={query}&page={page_num}")
            page.wait_for_load_state('domcontentloaded')




        browser.close()
    

if __name__ == '__main__':
    query = 'meta quest 3'
    export_location = './export'
    download_amazon_product_page(query=query, page_from=1, page_to =3, export_location=export_location)