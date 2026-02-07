import requests
import os

def fetch_rest_api(
    url: str,
    method: str = "GET",
    headers: dict | None = None,
    params: dict | None = None
):
    """
    Generic REST API loader
    """
    headers = headers or {}

    response = requests.request(
        method=method,
        url=url,
        headers=headers,
        params=params,
        timeout=15
    )

    response.raise_for_status()
    return response.json()
