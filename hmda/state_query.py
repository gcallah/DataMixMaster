import data.db_connect as dbc

import datasource.data_repos.state_repo as srepo

import hmda.fields as flds
HMDA_DB = 'hmdaDB'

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
    {
        'activity_year': '2021',
        'lei': '54930034MNPILHP25H80',
        'derived_msa-md': '99999',
        'state_code': 'AL',
        'county_code': '01043',
        'census_tract': '01043964701',
        'conforming_loan_limit': 'C',
        'derived_loan_product_type': 'Conventional:Second Lien',
        'derived_dwelling_category': 'Single Family (1-4 Units):Site-Built',
        'derived_ethnicity': 'Joint',
        'derived_race': 'Black',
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
        'loan_amount': 850000.0,
        'loan_to_value_ratio': 'NA',
        'interest_rate': 'NA',
    },
]


def fetch_loans(state_code: str, year: str, limit: int = dbc.DOC_LIMIT,
                other_params: dict = None) -> list:
    if not srepo.state_exists(state_code):
        return None
    collection = state_code
    params = {flds.YEAR: int(year)}
    db_nm = dbc.setup_connection(HMDA_DB)
    return dbc.select(db_nm, collection, filters=params, limit=limit,
                      no_id=True)
