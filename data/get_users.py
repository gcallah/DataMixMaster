#!/usr/bin/env python

import user_auth.models as mdls

if __name__ == '__main__':
    print(mdls.get_all_users_json(all_fields=True))
