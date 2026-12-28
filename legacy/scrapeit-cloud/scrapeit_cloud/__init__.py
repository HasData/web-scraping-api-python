import warnings

from web_scraping_api import WebScrapingAPI

__all__ = ['ScrapeitCloudClient']

ScrapeitCloudClient = WebScrapingAPI

warnings.warn(
    'scrapeit-cloud has moved to web-scraping-api. '
    'Run "pip install web-scraping-api" and use "from web_scraping_api import WebScrapingAPI".',
    FutureWarning,
    stacklevel=2,
)
