import warnings

from web_scraping_api import WebScrapingAPI

__all__ = ['ScrapeitCloudClient']

ScrapeitCloudClient = WebScrapingAPI

warnings.warn(
    'scrapeit-cloud has moved to hasdata-web-scraping-api. '
    'Run "pip install hasdata-web-scraping-api" and use "from web_scraping_api import WebScrapingAPI".',
    FutureWarning,
    stacklevel=2,
)
