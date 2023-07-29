"""
This module provides the UN Country query form.
"""

import common.form_filler as ff

import geo_data.un_subregion_fields as unsrgflds
import geo_data.un_subregion_query as unsrgqry

UN_COUNTRY_FORM_FLDS = [
    {
        ff.FLD_NM: unsrgflds.UN_SUBREGION,
        ff.QSTN: 'UN Subregion:',
        ff.CHOICES: unsrgqry.get_choices(),
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.DEFAULT: ff.ALL,
        ff.OPT: True,
    }
]


def get_form() -> list:
    return UN_COUNTRY_FORM_FLDS


def get_form_descr():
    """
    For Swagger!
    """
    return ff.get_form_descr(UN_COUNTRY_FORM_FLDS)


def get_fld_names() -> list:
    return ff.get_fld_names(UN_COUNTRY_FORM_FLDS)


def main():
    print(f'Form: {get_form()=}')
    print(f'Form: {get_form_descr()=}')
    print(f'Field names: {get_fld_names()=}')


if __name__ == "__main__":
    main()
