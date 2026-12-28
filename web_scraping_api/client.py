import re

from requests import request, Response

from .default_headers import default_headers


def _rename_keys(values: dict) -> dict:
    return {re.sub(r"_([a-z])", lambda m: m.group(1).upper(), key): value for key, value in values.items()}


def _to_api_params(params: dict) -> dict:
    # Old parameter names (proxy_country, wait_for, js_scenario) still work
    result = _rename_keys(params)

    if isinstance(result.get("jsScenario"), list):
        result["jsScenario"] = [_rename_keys(step) for step in result["jsScenario"]]

    return result


class WebScrapingAPI:
    api_url = "https://api.hasdata.com/scrape/web"

    def __init__(self, api_key: str):
        self.api_key = api_key

    def scrape(self, params: dict, **kwargs) -> Response:
        headers = {**default_headers, "x-api-key": self.api_key}
        body = {**_to_api_params(params), "source": "python_sdk"}

        kwargs.setdefault("timeout", 300)

        return request("POST", self.api_url, json=body, headers=headers, **kwargs)
