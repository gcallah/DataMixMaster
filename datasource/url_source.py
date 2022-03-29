"""
Base class for data that comes from URLs.
"""
import validators

API_KEY_FLD = 'api_key'


class UrlSource():
    """
    url -- duh! NOT an optional parameter for a URLSource.
    """
    def __init__(self, url, **kwargs):
        if not validators.url(url):
            raise ValueError(f'Invalid URL: {url=}')
        self.url = url
