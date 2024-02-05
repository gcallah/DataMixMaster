"""
This module provides the HMDA state query form.
"""

import backendcore.data.form_filler as ff

import geo_data.county_query as cqry
import geo_data.state_query as sqry

import hmda.flds_interface as flds
import hmda.flds_descrs as fldsd
import hmda.state_query as sq

# guide number for front end forms:
NAME_LEN = 80
DESCR_LEN = 255


def get_counties():
    return cqry.get_choices()


def get_states():
    """
    In case the HDMA list ever differs from the standard state list:
    """
    return sqry.get_choices()


def get_special_params():
    return {sq.COL_HDR_PARAM: 'Query based on aggregate col header.'}


HMDA_FORM_FLDS = [
    {
        ff.FLD_NM: fldsd.STATE,
        ff.QSTN: 'State:',
        ff.CHOICES: get_states(),
        ff.PARAM_TYPE: ff.PATH,
        ff.SUBFIELDS: [
            {
                ff.FLD_NM: fldsd.COUNTY,
                ff.QSTN: 'County:',
                ff.CHOICES: get_counties(),
                ff.OPT: True,
                ff.DEFAULT: ff.ALL,
                ff.PARAM_TYPE: ff.QUERY_STR,
            }
        ],
    },
    {
        ff.FLD_NM: fldsd.YEAR,
        ff.QSTN: 'Year:',
        ff.CHOICES: flds.get_choices(fldsd.YEAR),
        ff.PARAM_TYPE: ff.PATH,
    },
    {
        ff.FLD_NM: fldsd.CENSUS_TRACT,
        ff.QSTN: 'Census tract:',
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.REQ_LEN: fldsd.CENSUS_TRACT_LEN,
        ff.INPUT_TYPE: ff.NUMERIC,
    },
    {
        ff.FLD_NM: fldsd.LTV,
        ff.QSTN: 'Loan-To-Value ratio:',
        ff.CHOICES: flds.get_choices(fldsd.LTV),
        ff.OPT: True,
        ff.RANGE: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: fldsd.LOAN_AMT,
        ff.QSTN: 'Loan amount:',
        ff.CHOICES: flds.get_choices(fldsd.LOAN_AMT),
        ff.OPT: True,
        ff.RANGE: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: fldsd.INCOME,
        ff.QSTN: 'Income:',
        ff.CHOICES: flds.get_choices(fldsd.INCOME),
        ff.OPT: True,
        ff.RANGE: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: fldsd.INT_RATE,
        ff.QSTN: 'Interest rate:',
        ff.CHOICES: flds.get_choices(fldsd.INT_RATE),
        ff.OPT: True,
        ff.RANGE: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: fldsd.PROD_TYPE,
        ff.QSTN: 'Loan type:',
        ff.CHOICES: flds.get_choices(fldsd.PROD_TYPE),
        ff.OPT: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: fldsd.PURPOSE,
        ff.QSTN: 'Loan purpose:',
        ff.CHOICES: flds.get_choices(fldsd.PURPOSE),
        ff.OPT: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: fldsd.PURCH_TYPE,
        ff.QSTN: 'Loan purchaser:',
        ff.CHOICES: flds.get_choices(fldsd.PURCH_TYPE),
        ff.OPT: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: fldsd.ACTION,
        ff.QSTN: 'Action taken:',
        ff.CHOICES: flds.get_choices(fldsd.ACTION),
        ff.OPT: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: fldsd.DENIAL_REASON1,
        ff.QSTN: 'Main denial reason:',
        ff.CHOICES: flds.get_choices(fldsd.DENIAL_REASON1),
        ff.OPT: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: fldsd.DENIAL_REASON2,
        ff.QSTN: 'Secondary denial reason:',
        ff.CHOICES: flds.get_choices(fldsd.DENIAL_REASON2),
        ff.OPT: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: fldsd.RACE,
        ff.QSTN: 'Race of borrower:',
        ff.CHOICES: flds.get_choices(fldsd.RACE),
        ff.OPT: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: fldsd.ETHN,
        ff.QSTN: 'Ethnicity of borrower:',
        ff.CHOICES: flds.get_choices(fldsd.ETHN),
        ff.OPT: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    }
]


def get_form():
    return HMDA_FORM_FLDS


def get_form_descr():
    return ff.get_form_descr(HMDA_FORM_FLDS)


def get_fld_names():
    return ff.get_fld_names(HMDA_FORM_FLDS)


def get_query_fld_names():
    return ff.get_query_fld_names(HMDA_FORM_FLDS)


def main():
    print(f'Form Description: {get_form_descr()=}')


if __name__ == "__main__":
    main()
