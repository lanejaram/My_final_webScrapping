import requests 
from bs4 import BeautifulSoup 
from requests.adapters import HTTPAdapter 
from urllib3.util.retry import Retry
import pandas as pd
from datetime import datetime
from tqdm import tqdm
import time
def extract_product_name(tag):
    """Extract product name from the dummy tag."""
    # extract product's name tag
    product_name_tag = tag.find('a', class_='name')
    # extract product's name using text attribute
    product_name = product_name_tag.text
    return product_name

def extract_product_price(tag):
    """Extract product price from the dummy tag."""
    # extract product's price tag
    product_price_tag = tag.find('p', class_='product-price mt-1')
    #product_price = product_price_tag.text
    if product_price_tag.text=="":
        product_price_tag = tag.find('span', class_='product-sale-price')
        # extract product's price using text attribute
    product_price = product_price_tag.text
        # remove unwanted characters from price
    product_price = product_price.replace("Ks", "")
    product_price = product_price.replace(",", "")   
    #product_price = float(product_price) # change str to int type
    return product_price
# Create empty lists to store extracted data
product_name_list = [] # to store extracted product name
product_price_list = []

def main():
   
    default_url = "https://www.citymall.com.mm/citymall/my/c/id05011"

    url = default_url

    extracted_url_list = [default_url, ]
    while True:

        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
                   "AppleWebKit/537.36 (KHTML, like Gecko)"
                   "Chrome/120.0.0.0 Safari/537.36",
                   "Accept-Encoding":"identity"}

        session = requests.Session()
        retry = Retry(total=5, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504]) 
        session.mount("https://", HTTPAdapter(max_retries=retry))

        response = session.get(url, headers=headers, timeout=30) 
        #print(response.status_code)

        bsObj = BeautifulSoup(response.text, "html5lib")

        next_link_tag = bsObj.find('a', class_ = 'page-link next')

        next_link_text = next_link_tag.get('href')

        if next_link_text != '#':
            next_link_part = next_link_text.split("/")[-1]
            next_link_url = default_url.replace('id05011', next_link_part)
            #print(next_link_url)
            url = next_link_url
            extracted_url_list.append(url)
            time.sleep(2)
        else:
            print("All pages are scraped.")
            break

    #print(extracted_url_list)
           
    # find main div tags
        main_tags = bsObj.find_all('div', class_='product-info')
        for dummy_tag in main_tags:
            try:
               product_name_2 = extract_product_name(dummy_tag)
               product_name_list.append(product_name_2)
               product_price_2 = extract_product_price(dummy_tag)
               product_price_list.append(product_price_2)
                               
               time.sleep(0)
            except:
               print(dummy_tag)
               raise
               break
  # Export data as an Excel file.
    data_dic = {"Product Name":product_name_list,
                    "Product Price":product_price_list
                    }

    # Create a dataframe
    df = pd.DataFrame(data_dic)
    # Create filename version and save as excel file.
    time_str = datetime.now().strftime("%H-%M-%S")
    df.to_excel("Output " + time_str + ".xlsx", index=False)
    print("All steps are completed!")
        
if __name__=="__main__":
    main()
