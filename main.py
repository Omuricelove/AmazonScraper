from pathlib import Path
from collections import namedtuple
from bs4 import BeautifulSoup
import pandas as pd
from amazon_page_downloader import download_amazon_product_page


amazon = namedtuple('AmazonProduct', ['name', 'price', 'url'])

def extract_product_summary(product_element):
    name_element = product_element.select_one("h2 span")
    product_name = name_element.text.strip() if name_element else None

    link_element = product_element.select_one("a.a-link-normal")
    product_url = "https://www.amazon.com" + link_element["href"] if link_element else None

    price = None
    
    for selector in [".a-price .a-offscreen", ".a-offscreen", ".a-price-whole"]:
        price_element = product_element.select_one(selector)
        if price_element:
            price = price_element.text.strip()
            break

    return amazon(name=product_name, price=price, url=product_url)

if __name__ == '__main__':
    query = "Tesla Model 3"
    source_dir = Path("./export")
    if not source_dir.exists():
        raise FileExistsError(f'{source_dir} is not found')
    download_amazon_product_page(query=query, page_from=1, page_to=5, export_location=source_dir)
    
    records = []
    ignore_sponsored = False
    
    for html_file in source_dir.glob(f'{query}*.html'):
        with open(html_file, 'r', encoding='utf-8') as f:
            soup = BeautifulSoup(f, 'html.parser')

        print(f'Processing file{html_file}') 
        result_list = soup.find('div', 's-main-slot s-result-list s-search-results sg-row')
        products = result_list.find_all('div',
             {
                        'data-index':True,                   
                        'data-asin': True,
                        'data-component-type': lambda value: value and value.startswith('s-search-result'),
                        'data-cel-widget': lambda value:  value and value.startswith('search_result_')
             }
         )
        for product in products:
            if ignore_sponsored:
                if not 'Sponsored' in product.text.strip():
                    product_summary = extract_product_summary(product)
                    records.append(product_summary)
            else:
                product_summary = extract_product_summary(product)
                records.append(product_summary)
                
    df = pd.DataFrame(records)
    df.to_csv(f'{query}_demo.csv', index=False, encoding='utf-8-sig')
    print('File Saved')