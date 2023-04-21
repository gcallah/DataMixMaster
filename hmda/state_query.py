import data.db_connect as dbc

import datasource.data_repos.state_repo as srepo

import hmda.fields as flds
HMDA_DB = dbc.HMDA_DB

TEST_LOANS = [
    {
        'activity_year': '2021',
        'lei': '54930034MNPILHP25H80',
        'derived_msa-md': '99999',
        'state_code': 'AL',
        'county_code': '01043',
        'census_tract': '01043964700',
        'conforming_loan_limit': 'C',
        'derived_loan_product_type': 'Conventional:First Lien',
        'derived_dwelling_category': 'Single Family (1-4 Units):Site-Built',
        'derived_ethnicity': 'Joint',
        'derived_race': 'White',
        'derived_sex': 'Joint',
        'action_taken': '4',
        'purchaser_type': '0',
        'preapproval': '2',
        'loan_type': '1',
        'loan_purpose': '1',
        'lien_status': '1',
        'reverse_mortgage': '2',
        'open-end_line_of_credit': '2',
        'business_or_commercial_purpose': '2',
        'loan_amount': 525000.0,
        'loan_to_value_ratio': 'NA',
        'interest_rate': 'NA',
    },
]


def handle_range_params(params, opt_params):
    """
    Create range parameter query specs.
    """
    del_list = []
    for param in opt_params:
        if flds.is_range_fld(param):
            print(f'{param=} is range field')
            low_val = flds.get_low_val(param, opt_params[param])
            print(f'{low_val =}')
            hi_val = flds.get_high_val(param, opt_params[param])
            print(f'{hi_val =}')
            params[param] = {dbc.GTE: low_val, dbc.LTE: hi_val}
            del_list.append(param)
    for param in del_list:
        del opt_params[param]
    return params


def handle_int_params(params, opt_params):
    # must change the strings passed from endpoint into ints if possible:
    for param in opt_params:
        try:
            params[param] = int(opt_params[param])
        except ValueError:
            params[param] = opt_params[param]
    return params


def fetch_loans(state_code: str, year: str, limit: int = dbc.DOC_LIMIT,
                opt_params: dict = None) -> list:
    if not srepo.state_exists(state_code):
        return None
    collection = state_code
    params = {flds.YEAR: int(year)}
    if opt_params:
        params = handle_range_params(params, opt_params)
        params = handle_int_params(params, opt_params)
    db_nm = dbc.setup_connection(HMDA_DB)
    return dbc.select(db_nm, collection, filters=params, limit=limit,
                      no_id=True)
