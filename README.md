CityMall Product Scraper

This Python script scrapes product information from the CityMall
 e-commerce website. It extracts the product names and prices, then stores the data in an Excel file for further analysis or use.

Features

Automatic Pagination Handling: The script automatically navigates through multiple pages of product listings.

Data Extraction: It extracts product names and prices from each product listing on the page.

Error Handling: Built-in retry mechanism in case of request failures (status codes 429, 500, 502, 503, 504).

Excel Output: Outputs the scraped data as a well-formatted Excel file with product names and prices.

Requirements

Before running the script, ensure that you have the required Python libraries installed. You can install them using the following:

pip install requests beautifulsoup4 pandas tqdm


requests: For making HTTP requests.

beautifulsoup4: For parsing and extracting data from HTML.

pandas: For handling and saving the scraped data into a DataFrame and exporting to Excel.

tqdm: For progress bar in long-running loops.

How it works

Start URL: The script begins by scraping the product listings from a default CityMall URL (https://www.citymall.com.mm/citymall/my/c/id05011).

Pagination: It automatically detects and follows pagination links to scrape all pages of product listings.

Data Extraction: For each product, it extracts the name and price using BeautifulSoup.

Excel Output: After scraping all the pages, the data is saved in an Excel file named Output HH-MM-SS.xlsx, where HH-MM-SS corresponds to the current time when the file is saved.

Example Output

The script will generate an Excel file with two columns:

Product Name: The name of the product.

Product Price: The price of the product.

The Excel file will be saved in the same directory as the script.

How to Run

Clone the repository or download the script.

Install the required libraries using pip install -r requirements.txt (or manually as mentioned above).

Run the script with the following command:

python citymall_scraper.py


The script will output an Excel file with the extracted data.

Notes

Rate Limiting: The script is designed to handle rate limits gracefully. If you encounter issues with requests being throttled or failing, the script retries automatically up to 5 times.

Error Handling: If an error occurs during scraping, the script will print out the problematic tag and stop execution.

License

This project is open source and available under the MIT License. See the LICENSE
 file for more details.

Acknowledgments

This script uses BeautifulSoup for HTML parsing and pandas for handling data storage and export.

Thanks to the CityMall
 website for providing the data.
