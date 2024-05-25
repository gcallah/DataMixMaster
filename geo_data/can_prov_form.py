"""
This module provides the Canada province state query form.
"""

import backendcore.data.form_filler as ff

import geo_data.can_region_query as crqry

from geo_data.can_prov_fields import REGION


CAN_PROV_FORM_FLDS = [
    {
        ff.FLD_NM: REGION,
        ff.QSTN: 'Canadian Region:',
        ff.CHOICES: crqry.get_choices(),
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.DEFAULT: ff.ALL,
        ff.OPT: True,
    },
]


def get_form() -> list:
    return CAN_PROV_FORM_FLDS


def get_form_descr():
    """
    For Swagger!
    """
    return ff.get_form_descr(CAN_PROV_FORM_FLDS)


def get_fld_names() -> list:
    return ff.get_fld_names(CAN_PROV_FORM_FLDS)


def main():
    print(f'Form: {get_form()=}')
    print(f'Form: {get_form_descr()=}')
    print(f'Field names: {get_fld_names()=}')


if __name__ == "__main__":
    main()
