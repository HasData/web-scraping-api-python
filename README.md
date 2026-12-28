# Web Scraping API for Python

Get any web page as HTML, Markdown, text or JSON with the [Web Scraping API](https://hasdata.com/apis/web-scraping-api?utm_source=github&utm_medium=syndication&utm_campaign=web-scraping-api-python) from HasData. The API handles proxies and JavaScript rendering.

[Get an API key](https://app.hasdata.com/sign-up?utm_source=github&utm_medium=syndication&utm_campaign=web-scraping-api-python) | [API documentation](https://docs.hasdata.com/apis/web-scraping-api/quickstart?utm_source=github&utm_medium=syndication&utm_campaign=web-scraping-api-python)

## Install

```bash
pip install hasdata-web-scraping-api
```

## Quick start

```python
from web_scraping_api import WebScrapingAPI

client = WebScrapingAPI("YOUR_API_KEY")

response = client.scrape({
    "url": "https://example.com",
    "outputFormat": ["html", "markdown"],
})

print(response.json()["markdown"])
```

## Methods and parameters

| Method | What it does |
| --- | --- |
| `scrape(params)` | Loads a page and returns a `requests.Response` with its content |

Parameters:

| Parameter | What it does |
| --- | --- |
| `url` | Required. Page to load |
| `outputFormat` | List: `html`, `text`, `markdown`, `json`. With one of the first three alone, the API returns the page itself, not JSON |
| `jsRendering` | Load the page in a browser and run its JavaScript |
| `autoMode` | Let the API pick the proxy type and JavaScript rendering for the page |
| `proxyType`, `proxyCountry` | `datacenter` or `residential`, and a country code such as `US` |
| `waitFor`, `wait` | CSS selector to wait for, or a pause in milliseconds |
| `jsScenario` | Clicks, scrolling and form input before the page is read |
| `extractRules` | CSS selectors for the fields you need, for example `{ "title": "h1" }` |
| `aiExtractRules` | Fields for AI to extract from the page |
| `screenshot` | Take a screenshot of the page |

All parameters are in the documentation: [Web Scraping API](https://docs.hasdata.com/apis/web-scraping-api/api-params?utm_source=github&utm_medium=syndication&utm_campaign=web-scraping-api-python).

## Response

Shortened:

```json
{
  "requestMetadata": {"id": "b70ccd60-29c9-45ae-ae29-77c1318d990d", "status": "ok"},
  "statusCode": 200,
  "headers": {"content-type": "text/html; charset=utf-8", "server": "cloudflare"},
  "cookies": [],
  "content": "<!DOCTYPE html><html lang=\"en\"><head><meta charset=\"utf-8\"><...",
  "markdown": "This domain is for use in documentation examples without needing permission..."
}
```

## Errors

The client returns a `requests.Response` and does not raise on API errors, so check `status_code`:

- **401**: the API key is wrong.
- **422**: a parameter is missing or invalid. The `errors` list in the body names each field and the rule it broke.
- **429**: too many requests at the same time for your plan. Wait for a running request to finish, then try again.

```python
response = client.scrape({})

if response.status_code != 200:
    print(response.status_code, response.text)
```

A request waits up to 300 seconds. To change that, pass `timeout=60` after the parameters.

## Free plan

The free plan includes 1,000 credits every month, no credit card required. See [plans and pricing](https://hasdata.com/prices?utm_source=github&utm_medium=syndication&utm_campaign=web-scraping-api-python).

## Migrating from scrapeit-cloud

This package was `scrapeit-cloud`, formerly Scrape-It.Cloud. Your API key stays the same.

```bash
pip uninstall scrapeit-cloud
pip install hasdata-web-scraping-api
```

```python
# before
from scrapeit_cloud import ScrapeitCloudClient
# after
from web_scraping_api import WebScrapingAPI
```

The page is now at the top level of the JSON, in `content`, not in `scrapingResult`. The parameters are now in camelCase, such as `proxyCountry`. The old names, such as `proxy_country`, still work, except `window_width` and `window_height`, which the API no longer has.

## License

MIT
