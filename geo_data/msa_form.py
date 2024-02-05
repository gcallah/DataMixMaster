"""
This module provides the HMDA state query form.
"""

import backendcore.data.form_filler as ff

import geo_data.state_query as sqry

import geo_data.msa_fields as mflds


def get_states():
    """
    In case the MSA list ever differs from the standard state list:
    """
    return sqry.get_choices()


MSA_FORM_FLDS = [
    {
        ff.FLD_NM: mflds.STATES,
        ff.QSTN: 'State:',
        ff.CHOICES: get_states(),
        ff.MULTI: True,  # user can pick more than one field!
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.DEFAULT: ff.ALL,
    },
]


def get_form() -> list:
    return MSA_FORM_FLDS


def get_form_descr():
    """
    For Swagger!
    """
    return ff.get_form_descr(MSA_FORM_FLDS)


def get_fld_names() -> list:
    return ff.get_fld_names(MSA_FORM_FLDS)


def main():
    print(f'Form: {get_form()=}')
    print(f'Form: {get_form_descr()=}')
    print(f'Field names: {get_fld_names()=}')


if __name__ == "__main__":
    main()
