"""
This class provides the HMDA aggregate query form.
"""

import backendcore.data.form_filler as ff

import geo_data.division_query as divqry
import geo_data.region_query as regqry

import hmda.flds_descrs as fldsd
import hmda.flds_interface as fldsi
import hmda.state_query_form as sqf

# guide number for front end forms:
NAME_LEN = 80
DESCR_LEN = 255

NATIONAL = 'national'
REGIONAL = 'regions'
DIVISIONAL = 'divisions'
STATES = 'states'
FIELDS = 'fields'
TYPE = 'type'


def get_query_fld_names():
    flds = sqf.get_query_fld_names()
    flds.remove(fldsd.CENSUS_TRACT)
    flds.append(fldsd.AVG_LTV)
    flds.append(fldsd.MED_LOAN_AMT)
    flds.append(fldsd.LIN_MED_DEBT_TO_INC)
    return flds


def get_choices():
    choices = {}
    fld_names = get_query_fld_names()
    for fld in fld_names:
        choices[fld] = fldsi.get_sub_fld(fld, ff.DISP_NAME)
    return choices


ALL_CHOICES = list(get_choices().keys())


AGGR_FORM_FLDS = [
    {
        ff.FLD_NM: FIELDS,
        ff.QSTN: 'Which fields do you want to include?',
        ff.CHOICES: get_choices(),
        ff.MULTI: True,  # user can pick more than one field!
        ff.OPT: False,
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.DEFAULT: ALL_CHOICES,
    },
    {
        ff.FLD_NM: NATIONAL,
        ff.QSTN: 'Do you want to include national aggregates?',
        ff.CHOICES: ff.BOOL_CHOICES,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: REGIONAL,
        ff.QSTN: 'Which regional aggregates do you want to include?',
        ff.CHOICES: regqry.get_choices(),
        ff.MULTI: True,  # user can pick more than one state!
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.DEFAULT: ff.NONE,
        ff.OPT: True,
    },
    {
        ff.FLD_NM: DIVISIONAL,
        ff.QSTN: 'Which divisional aggregates do you want to include?',
        ff.CHOICES: divqry.get_choices(),
        ff.MULTI: True,  # user can pick more than one state!
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.DEFAULT: ff.NONE,
        ff.OPT: True,
    },
    {
        ff.FLD_NM: STATES,
        ff.QSTN: 'Which states do you want to include?',
        ff.CHOICES: sqf.get_states(),
        ff.MULTI: True,  # user can pick more than one state!
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.DEFAULT: ff.NONE,
        ff.OPT: True,
    }
]


def get_form():
    return AGGR_FORM_FLDS


def get_form_descr():
    return ff.get_form_descr(AGGR_FORM_FLDS)


def main():
    print(f'Form Description: {get_form_descr()=}')


if __name__ == "__main__":
    main()
