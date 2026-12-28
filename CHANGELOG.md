# Changelog

## 2.0.0

- Fixed: every request returned 404, because the client called an old address.
- Changed: the page is in `content` at the top level of the JSON.
- Renamed: `scrapeit-cloud` is now `hasdata-web-scraping-api`, `ScrapeitCloudClient` is now `WebScrapingAPI`.
- Changed: the parameters are in camelCase. The old snake_case names still work.
- Removed: `window_width` and `window_height`, which the API no longer has.
- Added: a request timeout of 300 seconds.
