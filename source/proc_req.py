#!/usr/bin/env python3

# Copyright © 2020-2021 API MixMaster LLC. All rights reserved.
import logging
import json
import os
import sys
from http.client import OK

from propargs.propargs import PropArgs

logger = logging.getLogger(__name__)
logger.info(f'subprocess python path: {sys.path}')
logger.info(f'subprocess cwd: {os.getcwd()}')

from source.constants import SUB_PROC_RESP_SEP  # noqa
from exceptions.exceptions import ExceptionWithCodeAndMsg  # noqa
from source.fetch import fetch  # noqa
from aql.spec import assemble_spec  # noqa


def main():
    try:
        pa = PropArgs.create_props('props', prop_dict=_env_to_prop_dict())
        kwargs = _pa_to_kwargs(pa)

        api_ids = kwargs.get('API_IDS')
        if api_ids:
            api_ids = api_ids.split(',')

        spec = assemble_spec(
            api_ids=api_ids,
            spec_file_nm=kwargs.get('SPEC_FILE_NM'),
            spec_str=kwargs.get('SPEC_STR'),
            **kwargs
        )

        logger.info(f'AQL spec: {spec}')

        ds = fetch(spec)

        logger.info(f'Resulting DataFrame: {ds.data}')

    except ExceptionWithCodeAndMsg as ex:
        http_code = ex.http_code
        payload = ex.message

    else:
        http_code = OK
        payload = json.dumps(ds.to_json())

    print(f'{http_code}{SUB_PROC_RESP_SEP}{payload}')


def _env_to_prop_dict():
    """
    Assemble all environment variables into a dict that can initialize PropArgs
    """
    env = os.environ
    return {k: dict(val=val) for k, val in env.items()}


def _pa_to_kwargs(pa: PropArgs):
    """
    Return PropArgs as dict.
    """
    return {k: pa.get(k) for k in pa}


if __name__ == "__main__":
    main()
