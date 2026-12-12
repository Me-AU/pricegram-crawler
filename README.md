# Pricegram crawler

Python retailer scripts for [Pricegram](https://github.com/Me-AU/pricegram), a team price-comparison project. Collection is split into discovering product links and extracting details. Several retailer scripts use Selenium for browser interaction and Beautiful Soup for parsing.

| Retailer | Example |
|---|---|
| Czone | [Discover product links](Scraping/Czone/fetch_links.py) · [Extract product details and write JSON](Scraping/Czone/product_scraper.py) |
| TechGlobe | [Discover product links](Scraping/TechGlobe/fetch_links.py) · [Extract product details and write JSON](Scraping/TechGlobe/product_scraper.py) |
| Daraz | [Search results](Scraping/Daraz/search_results.py) · [Product page](Scraping/Daraz/product_page.py) |
| MegaPK and PriceOye | [MegaPK scripts](Scraping/MegaPK) · [PriceOye scripts](Scraping/PriceOye) |

This fork retains the shared team history. My changes include [organizing scripts into functions](https://github.com/Me-AU/pricegram-crawler/commit/3a8cd28), [handling collection errors](https://github.com/Me-AU/pricegram-crawler/commit/89dda3a) and [updating browser-driver setup](https://github.com/Me-AU/pricegram-crawler/commit/86be35b). [Team crawler repository](https://github.com/Muhammad-AB/pricegram-crawler)

The scripts depend on the page structure and browser setup they were written for. The repository is an archive of the crawler work.
