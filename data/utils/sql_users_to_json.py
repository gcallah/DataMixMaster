#!/usr/bin/env python

import json

import user_auth.models as mdls

if __name__ == '__main__':
    json_output = json.dumps(mdls.get_all_users_json(all_fields=True),
                             indent=4)
    print(json_output)
