# Pricegram crawler

One retailer puts a model number in a specifications table. Another puts it in the listing title. A shopper still expects the two offers to appear side by side.

As Pricegram’s founding data engineer I designed how our comparison product would collect and represent offers. I separated catalog discovery from product parsing and built retailer-specific crawlers. [Inspect the original scripts](#the-team-project) or **[compare two fictional offers in your browser](https://me-au.github.io/engineering-case-studies/price.html)**.

[![Python tests](https://github.com/Me-AU/pricegram-crawler/actions/workflows/tests.yml/badge.svg)](https://github.com/Me-AU/pricegram-crawler/actions/workflows/tests.yml)

**Which shop is cheaper once delivery is included?** Arc Supply lists the lamp for PKR 4,950. Elm Market lists it for PKR 5,100. Adding Arc’s PKR 300 delivery charge reverses the order. Elm’s warranty field is missing, so the comparison leaves it unknown.

[![Fictional Beam Mini comparison. Elm Market costs 5,100 delivered and Arc Supply costs 5,250.](example/comparison.png)](https://me-au.github.io/engineering-case-studies/price.html)

[Save the comparison](example/comparison.html) and open the HTML file locally. Switch between **Item only** and **With delivery**. The example uses two invented shops.

## Reproduce the comparison

Use Python 3.10 or later from the repository root. No browser automation, network or third-party packages are needed.

```sh
python example/compare.py
python example/report.py
python -m unittest discover -s example -v
```

1. Discover product links in [Arc’s index](example/fixtures/arc/index.html) and [Elm’s index](example/fixtures/elm/index.html). Ignore navigation and repeated product links.
2. Parse Arc’s definition list and Elm’s metadata. The example maps `BM-20` and `BM 20` to the same model because these fixture codes use interchangeable separators.
3. Compare the [expected JSON](example/expected.json) with the command output. Each offer retains its source path. A missing warranty stays `null`, while an explicit zero delivery fee stays zero.

The [fixture parser](example/compare.py) and [report generator](example/report.py) are independent teaching examples. The matching rule is specific to these inputs. A real catalog also has variants, seller-specific identifiers and titles that can disagree.

## The team project

Our [five-person founding team](https://github.com/Me-AU/pricegram) reached the [NUST FICS 2023 finals](https://seecs.nust.edu.pk/wp-content/uploads/2025/05/BESE-2025-Graduate-Booklet.pdf#page=33). See my changes to [script structure](https://github.com/Me-AU/pricegram-crawler/commit/3a8cd28), [error handling](https://github.com/Me-AU/pricegram-crawler/commit/89dda3a) and [driver setup](https://github.com/Me-AU/pricegram-crawler/commit/86be35b).

| Retailer | Example |
|---|---|
| Czone | [Discover product links](Scraping/Czone/fetch_links.py) · [Extract product details and write JSON](Scraping/Czone/product_scraper.py) |
| TechGlobe | [Discover product links](Scraping/TechGlobe/fetch_links.py) · [Extract product details and write JSON](Scraping/TechGlobe/product_scraper.py) |
| Daraz | [Search results](Scraping/Daraz/search_results.py) · [Product page](Scraping/Daraz/product_page.py) |
| MegaPK and PriceOye | [MegaPK scripts](Scraping/MegaPK) · [PriceOye scripts](Scraping/PriceOye) |

The [team crawler](https://github.com/Muhammad-AB/pricegram-crawler) uses Selenium and Beautiful Soup in several retailer scripts. The archive reflects store layouts and browser tooling at the time. The original frontend is unavailable to anonymous visitors, and the local example runs independently of the full product.
