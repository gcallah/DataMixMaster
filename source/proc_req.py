#!/usr/bin/env python3

# Copyright © 2020 API MixMaster LLC. All rights reserved.
import json
import os
from propargs.propargs import PropArgs

from source.fetch import fetch
from source.spec import assemble_spec


def main():
    prop_dict = _env_to_prop_dict()
    pa = PropArgs.create_props('props', prop_dict=prop_dict)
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

    ds = fetch(spec)

    # print double-quoted json to std-out
    print(json.dumps(ds.to_json()))


def _env_to_prop_dict():
    env = os.environ
    return {k: dict(val=val) for k, val in env.items()}


def _pa_to_kwargs(pa: PropArgs):
    return {k: pa.get(k) for k in pa}


if __name__ == "__main__":
    main()
