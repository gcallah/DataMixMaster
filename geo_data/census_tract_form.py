"""
This module provides the HMDA state query form.
"""

import common.form_filler as ff

import geo_data.county_query as cqry
import geo_data.state_query as sqry

import geo_data.census_tract_fields as ctflds


def get_counties():
    return cqry.get_choices()


def get_states():
    return sqry.get_choices()


CTRACT_FORM_FLDS = [
    {
        ff.FLD_NM: ctflds.STATE_FIPS,
        ff.QSTN: 'State:',
        ff.CHOICES: get_states(),
        ff.PARAM_TYPE: ff.PATH,
        ff.SUBFIELDS: [
            {
                ff.FLD_NM: ctflds.COUNTY_CODE,
                ff.QSTN: 'County:',
                ff.CHOICES: get_counties(),
                ff.PARAM_TYPE: ff.QUERY_STR,
            }
        ],
    },
]


def get_form() -> list:
    return CTRACT_FORM_FLDS


def get_form_descr():
    """
    For Swagger!
    """
    return ff.get_form_descr(CTRACT_FORM_FLDS)


def get_fld_names() -> list:
    return ff.get_fld_names(CTRACT_FORM_FLDS)


def main():
    print(f'Form: {get_form()=}')
    print(f'Form: {get_form_descr()=}')
    print(f'Field names: {get_fld_names()=}')


if __name__ == "__main__":
    main()
