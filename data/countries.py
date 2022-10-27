"""
This is our interface to our countries data.
We never expect our users to add or delete countries (unless
Putin signs up!) so we make no provisions for that.
"""
import data.db_connect as dbc

SUCCESS = 0
CNTRY_DOESNT_EXIST = -2

CNTRY_COLLECT = 'countries'
CNTRY_CODE = 'three_char_code'  # we default to using the 3-char codes
CNTRY_CODE2 = 'two_char_code'  # but store these as well
CNTRY_NM = 'name'

A_KNOWN_CNT_CODE = 'BGD'  # for testing


# In the future, maybe we handle this differently.
db_nm = dbc.setup_connection(dbc.API_DB)


def cntry_as_dict(cntry):
    """
    This function feels a little fishy to me:
    couldn't we do this more easily since it is a dict?
    """
    return {CNTRY_CODE: cntry[CNTRY_CODE],
            CNTRY_NM: cntry[CNTRY_NM],
            CNTRY_CODE2: cntry[CNTRY_CODE2]}


def fetch_countries():
    """
    Fetch all countries: returns a list.
    """
    raw_cntry_list = dbc.fetch_all(db_nm, CNTRY_COLLECT,
                                   sort=dbc.ASC, sort_fld=CNTRY_NM)
    filt_cntry_list = []
    for cntry in raw_cntry_list:
        filt_cntry_list.append(cntry_as_dict(cntry))
    return filt_cntry_list


def fetch_countries_as_dict():
    """
    Sometimes it is more convenient to have a dictionary
    than a list!
    """
    cntry_list = fetch_countries()
    cntry_dict = {}
    for cntry in cntry_list:
        cntry_dict[cntry[CNTRY_CODE]] = cntry
    return cntry_dict
