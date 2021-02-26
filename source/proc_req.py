#!/usr/bin/env python3

# Copyright © 2020-2021 API MixMaster LLC. All rights reserved.
import logging
import json
import os
import sys
from http.client import OK
from pathlib import Path
from typing import Optional, List

import yaml
from propargs.propargs import PropArgs

from aql.parse import parse_aql
from source.constants import SUB_PROC_RESP_SEP  # noqa
from exceptions.exceptions import (
    ExceptionWithCodeAndMsg,
    FileNotFoundErrorWithMsg  # noqa
)
from source.fetch import fetch  # noqa

logger = logging.getLogger(__name__)
logger.info(f'subprocess python path: {sys.path}')
logger.info(f'subprocess cwd: {os.getcwd()}')


AQL_DIR = os.getenv("AQL_DIR", default="../queries")


def main():
    try:
        pa = PropArgs.create_props('props', prop_dict=_env_to_prop_dict())
        kwargs = _pa_to_kwargs(pa)

        api_ids = kwargs.get('API_IDS')

        query_str = _get_query_str(
            api_ids=api_ids.split(',') if api_ids else None,
            spec_file_nm=kwargs.get('SPEC_FILE_NM'),
            spec_str=kwargs.get('SPEC_STR')
        )

        aql = parse_aql(query_str, **kwargs)

        logger.info(f'AQL query: {aql}')

        ds = aql.exec()

        logger.info(f'Resulting DataFrame: {ds.data}')

    except ExceptionWithCodeAndMsg as ex:
        http_code = ex.http_code
        payload = ex.message

    else:
        http_code = OK
        payload = json.dumps(ds.to_json())

    print(f'{http_code}{SUB_PROC_RESP_SEP}{payload}')


def _get_query_str(api_ids: List[str] = None,
                   spec_file_nm: Optional[str] = None,
                   spec_str: Optional[str] = None) -> str:
    if spec_str:
        return spec_str
    elif spec_file_nm:
        return _get_from_file(spec_file_nm)
    elif api_ids:
        return _make_query_str(api_ids)


def _get_from_file(file_nm):
    file_dir = Path(AQL_DIR)
    file = file_dir / file_nm
    try:
        query_str = file.read_text()
    except FileNotFoundError:
        raise FileNotFoundErrorWithMsg(
            f"Could not find an AQL file with the following name: {file_nm}"
        )
    return query_str


def _make_query_str(api_ids):
    return yaml.dump({
        'queries': [
            {'id': id_ for id_ in api_ids}
        ]
    })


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
