"""
This module provides the HMDA state query form.
"""

import common.form_filler as ff

import geo_data.region_fields as rflds


def get_regions():
    return rqry.fetch_regions()


REGION_FORM_FLDS = [
    {
        ff.FLD_NM: rflds.REGION_NM,
        ff.QSTN: 'Region:',
        ff.CHOICES: get_regions(),
        ff.MULTI: True,  # user can pick more than one field!
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.DEFAULT: ff.ALL,
    },
]


def get_form() -> list:
    return REGION_FORM_FLDS


def get_form_descr():
    """
    For Swagger!
    """
    return ff.get_form_descr(REGION_FORM_FLDS)


def get_fld_names() -> list:
    return ff.get_fld_names(REGION_FORM_FLDS)


def main():
    print(f'Form: {get_form()=}')
    print(f'Form: {get_form_descr()=}')
    print(f'Field names: {get_fld_names()=}')


if __name__ == "__main__":
    main()
