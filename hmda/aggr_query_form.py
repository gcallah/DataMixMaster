"""
This class provides the HMDA aggregate query form.
"""

import common.form_filler as ff

import hmda.state_query_form as sqf

import hmda.flds_descrs as fldsd

# guide number for front end forms:
NAME_LEN = 80
DESCR_LEN = 255

NATIONAL = 'national'
STATES = 'states'
FIELDS = 'fields'
TYPE = 'type'


def get_query_fld_names():
    flds = sqf.get_query_fld_names()
    flds.remove(fldsd.CENSUS_TRACT)
    return flds


AGGR_FORM_FLDS = [
    {
        ff.FLD_NM: FIELDS,
        ff.QSTN: 'Which fields do you want to include?',
        ff.CHOICES: get_query_fld_names(),
        ff.MULTI: True,  # user can pick more than one field!
        ff.OPT: True,
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.DEFAULT: ff.ALL,
    },
    # {
    #     ff.FLD_NM: NATIONAL,
    #     ff.QSTN: 'Do you want to include national aggregates?',
    #     ff.CHOICES: ff.BOOL_CHOICES,
    #     ff.PARAM_TYPE: ff.QUERY_STR,
    # },
    {
        ff.FLD_NM: STATES,
        ff.QSTN: 'Which states do you want to include?',
        ff.CHOICES: sqf.get_states(),
        ff.MULTI: True,  # user can pick more than one state!
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.DEFAULT: ff.ALL,
        ff.OPT: True,
    },
    #    {
    #        ff.FLD_NM: TYPE,
    #        ff.QSTN: 'What kind of aggregate do you want?',
    #        ff.CHOICES: ['average','default'],
    #        ff.MULTI: True,  # user can pick more than one type!
    #        ff.PARAM_TYPE: ff.QUERY_STR,
    #        ff.DEFAULT: 'default',
    #       ff.OPT: True,
    #     },
]


def get_form():
    return AGGR_FORM_FLDS


def get_form_descr():
    return ff.get_form_descr(AGGR_FORM_FLDS)


def main():
    print(f'Form Description: {get_form_descr()=}')


if __name__ == "__main__":
    main()
