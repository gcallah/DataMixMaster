"""
This module provides the HMDA state query form.
"""

import common.form_filler as ff

import datasource.data_repos.us_county_repo as uscrepo

import datasource.data_repos.state_repo as srepo

import ami.ami_fields as flds

# guide number for front end forms:
NAME_LEN = 80
DESCR_LEN = 255


def get_counties():
    return uscrepo.fetch_counties_by_state()


def get_states():
    """
    In case the AMI list ever differs from the standard state list:
    """
    return srepo.fetch_states()


AMI_FORM_FLDS = [
    {
        ff.FLD_NM: flds.STATE,
        ff.QSTN: 'State:',
        ff.CHOICES: get_states(),
        ff.MULTI: True,  # user can pick more than one field!
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.DEFAULT: ff.ALL,
        ff.SUBFIELDS: [
            {
                ff.FLD_NM: flds.FIPS,
                ff.QSTN: 'County:',
                ff.CHOICES: get_counties(),
                ff.MULTI: True,  # user can pick more than one field!
                ff.PARAM_TYPE: ff.QUERY_STR,
                ff.DEFAULT: ff.ALL,
            }
        ],
    },
    {
        ff.FLD_NM: flds.YEAR,
        ff.QSTN: 'Year:',
        ff.CHOICES: flds.get_choices(flds.YEAR),
        ff.MULTI: True,  # user can pick more than one field!
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.DEFAULT: ff.ALL,
    },
]


def get_form() -> list:
    return AMI_FORM_FLDS


def get_form_descr():
    return ff.get_form_descr(AMI_FORM_FLDS)


def get_fld_names() -> list:
    return ff.get_fld_names(AMI_FORM_FLDS)


def get_query_fld_names() -> list:
    return ff.get_query_fld_names(AMI_FORM_FLDS)


def main():
    print(f'Form: {get_form()=}')
    print(f'Form: {get_form_descr()=}')
    print(f'Field names: {get_fld_names()=}')


if __name__ == "__main__":
    main()
