import requests
from flask import current_app


def make_api_request(url, method='GET', **kwargs):
    headers = kwargs.pop('headers', {})

    api_key = current_app.config.get('API_KEY')
    if api_key:
        headers['Authorization'] = f'Bearer {api_key}'

    try:
        response = requests.request(method, url, headers=headers, **kwargs)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        current_app.logger.error(f'API request failed: {e}')
        raise
