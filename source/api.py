import importlib

from source.db import get_api_config


def call_endpoint(api_id):
    endpoint = _initialize_endpoint(api_id)
    return endpoint.get()


def _initialize_endpoint(api_id):
    api_config = get_api_config(api_id)

    APIClass = _import_api_class(api_config)
    endpoint = APIClass()

    _configure_endpoint(api_config, endpoint)

    return endpoint


def _import_api_class(api_config):
    module = importlib.import_module('source.api_endpoints')
    APIClass = getattr(module, api_config['name'])
    return APIClass


def _configure_endpoint(api_config, endpoint):
    endpoint.root_url = api_config['url']
    endpoint.api_key = api_config['api_key']
