"""
This module provides the HMDA state query form.
"""

import common.form_filler as ff

import datasource.data_repos.state_repo as srepo

import geo_data.county_fields as cflds


def get_states():
    """
    In case the COUNTY list ever differs from the standard state list:
    """
    return srepo.fetch_states()


COUNTY_FORM_FLDS = [
    {
        ff.FLD_NM: cflds.STATE,
        ff.QSTN: 'State:',
        ff.CHOICES: get_states(),
        ff.MULTI: True,  # user can pick more than one field!
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.DEFAULT: ff.ALL,
    },
]


def get_form() -> list:
    return COUNTY_FORM_FLDS


def get_form_descr():
    """
    For Swagger!
    """
    return ff.get_form_descr(COUNTY_FORM_FLDS)


def get_fld_names() -> list:
    return ff.get_fld_names(COUNTY_FORM_FLDS)


def main():
    print(f'Form: {get_form()=}')
    print(f'Form: {get_form_descr()=}')
    print(f'Field names: {get_fld_names()=}')


if __name__ == "__main__":
    main()
