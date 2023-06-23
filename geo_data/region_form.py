"""
This module provides the HMDA state query form.
"""

import common.form_filler as ff

import geo_data.region_fields as rflds


# Nothing to pick here!
REGION_FORM_FLDS = [
    {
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
