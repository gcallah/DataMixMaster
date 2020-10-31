#!/usr/bin/env python3

# Copyright © 2020 API MixMaster LLC. All rights reserved.
import json
import os

from source.fetch import fetch
from source.spec import assemble_spec


def main():
    api_ids = os.environ.get('API_IDS')
    spec_file_nm = os.environ.get('SPEC_FILE_NM')
    spec = assemble_spec(api_ids=api_ids.split(','),
                         spec_file_nm=spec_file_nm)

    ds = fetch(spec)

    # print double-quoted json
    print(json.dumps(ds.to_json()))


if __name__ == "__main__":
    main()
