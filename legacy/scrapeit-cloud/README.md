# scrapeit-cloud has moved to hasdata-web-scraping-api

This package is now [hasdata-web-scraping-api](https://pypi.org/project/hasdata-web-scraping-api/), the Python client for the [HasData Web Scraping API](https://hasdata.com/apis/web-scraping-api?utm_source=github&utm_medium=syndication&utm_campaign=web-scraping-api-python), formerly Scrape-It.Cloud.

```bash
pip install hasdata-web-scraping-api
```

```python
from web_scraping_api import WebScrapingAPI

client = WebScrapingAPI("YOUR_API_KEY")
```

Your API key stays the same. This last release of `scrapeit-cloud` installs `hasdata-web-scraping-api`, keeps the `ScrapeitCloudClient` name working, and shows a warning on import. It gets no further updates.

The API response has changed since version 1.x: the page is in `content` at the top level of the JSON, not in `scrapingResult`.

[API documentation](https://docs.hasdata.com/apis/web-scraping-api/quickstart?utm_source=github&utm_medium=syndication&utm_campaign=web-scraping-api-python)
