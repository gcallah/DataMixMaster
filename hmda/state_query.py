import backendcore.data.db_connect as dbc
from backendcore.data.databases.mongo_connect import GTE, LTE

import geo_data.state_query as sqry

import hmda.flds_interface as fldsi
import hmda.flds_descrs as fldsd
HMDA_DB = dbc.HMDA_DB
COL_HDR_PARAM = 'col_hdr'

TEST_LOANS = [
    {
        fldsd.YEAR: '2021',
        'lei': '54930034MNPILHP25H80',
        'derived_msa-md': '99999',
        fldsd.STATE: 'AL',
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

EXCLUDE_FLDS = [
    fldsd.APP_SEX_OBS,
    fldsd.CO_APP_SEX_OBS,
    fldsd.DENIAL_REASON3,
    fldsd.DENIAL_REASON4,
    fldsd.AUS3,
    fldsd.AUS4,
    fldsd.AUS5,
    fldsd.APP_ETHN3,
    fldsd.APP_ETHN4,
    fldsd.APP_ETHN5,
    fldsd.CO_APP_ETHN3,
    fldsd.CO_APP_ETHN4,
    fldsd.CO_APP_ETHN5,
    fldsd.APP_ETHN_OBS,
    fldsd.CO_APP_ETHN_OBS,
    fldsd.APP_RACE3,
    fldsd.APP_RACE4,
    fldsd.APP_RACE5,
    fldsd.CO_APP_RACE3,
    fldsd.CO_APP_RACE4,
    fldsd.CO_APP_RACE5,
    fldsd.APP_RACE_OBS,
    fldsd.CO_APP_RACE_OBS,
]

NOT_INTS = [
    fldsd.COUNTY,
]


def handle_range_params(params, opt_params):
    """
    Create range parameter query specs.
    """
    del_list = []
    for param in opt_params:
        if fldsi.is_range_fld(param):
            low_val = fldsi.get_low_val(param, opt_params[param])
            hi_val = fldsi.get_high_val(param, opt_params[param])
            params[param] = {GTE: low_val, LTE: hi_val}
            del_list.append(param)
    for param in del_list:
        del opt_params[param]
    return params


def try_convert_param(value):
    try:
        ret = int(value)
    except ValueError:
        ret = value
    return ret


def handle_int_params(params, opt_params):
    # must change the strings passed from endpoint into ints if possible:
    for param in opt_params:
        if param not in NOT_INTS:
            params[param] = try_convert_param(opt_params[param])
    return params


def handle_special_params(params, opt_params):
    if COL_HDR_PARAM in opt_params:
        (fld_nm, choice) = fldsi.col_hdr_rev_lookup(opt_params[COL_HDR_PARAM])
        if (fld_nm is None) or (choice is None):
            raise ValueError(f'Bad param: {opt_params[COL_HDR_PARAM]}')
        else:
            params[fld_nm] = choice
            # We have to add the value to opt_params so we get proper range
            # and int handling.
            opt_params[fld_nm] = choice
        del opt_params[COL_HDR_PARAM]
    return params


def fetch_loans(state_code: str, year: str, limit: int = dbc.DOC_LIMIT,
                opt_params: dict = None) -> list:
    if not sqry.state_exists(state_code):
        return None
    collection = state_code
    params = {fldsd.YEAR: int(year)}
    if opt_params:
        params = handle_special_params(params, opt_params)
        params = handle_range_params(params, opt_params)
        params = handle_int_params(params, opt_params)
    loans = dbc.select(HMDA_DB, collection, filters=params, limit=limit,
                       no_id=True, exclude_flds=EXCLUDE_FLDS)
    return loans
