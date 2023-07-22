"""
This module provides the UN Sub region query form.
"""

import common.form_filler as ff

import geo_data.un_region_fields as unrgflds
import geo_data.un_region_query as unrgqry

# Nothing to pick here!
SUB_REGION_FORM_FLDS = [
    {
        ff.FLD_NM: unrgflds.UN_REGION,
        ff.QSTN: 'US Region:',
        ff.CHOICES: unrgqry.get_choices(),
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.DEFAULT: ff.ALL,
        ff.OPT: True,
    }
]


def get_form() -> list:
    return SUB_REGION_FORM_FLDS


def get_form_descr():
    """
    For Swagger!
    """
    return ff.get_form_descr(SUB_REGION_FORM_FLDS)


def get_fld_names() -> list:
    return ff.get_fld_names(SUB_REGION_FORM_FLDS)


def main():
    print(f'Form: {get_form()=}')
    print(f'Form: {get_form_descr()=}')
    print(f'Field names: {get_fld_names()=}')


if __name__ == "__main__":
    main()
