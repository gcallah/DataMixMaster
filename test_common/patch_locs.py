# Collect common patch locations here!

CAT_QUERY = 'api_data.cat_query'
CAT_EXISTS = f'{CAT_QUERY}.exists'

FETCH_REPORT_DATA = 'report.create_report.fetch_data'

SECURITY = 'backendcore.security'
SEC_MANAGER = f'{SECURITY}.sec_manager'
SEC_MANAGER2 = SEC_MANAGER  # sec_manager2 was renamed sec_manager
IS_VALID_AUTH_KEY = f'{SEC_MANAGER2}.ActionChecks.is_valid_auth_key'
IS_PERMITTED = f'{SEC_MANAGER2}.is_permitted'

# Which user an auth key belongs to: patch it to fake a logged-in caller.
FETCH_ID_BY_AUTH_KEY = 'backendcore.users.query.fetch_id_by_auth_key'
