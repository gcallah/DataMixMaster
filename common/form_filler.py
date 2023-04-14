
"""
A utility for filling in a form in a notebook or
from the command line.
"""
FLD_NM = 'fld_nm'
QSTN = 'question'
DESCR = 'description'
OPT = 'optional'
CHOICES = 'choices'
DEFAULT = 'default'
TYPECAST = 'typecast'
LOW_VAL = 'low_val'
HI_VAL = 'hi_val'
INT = 'int'
BOOL = 'bool'
LIST = 'list'
INPUT_TYPE = 'input_type'
RECOMMENDED_PAGE = 'recommended_page'
URL = 'url'
PARAM_TYPE = 'param_type'
# two parameter types:
PATH = 'path'
QUERY_STR = 'query_string'
# some input types:
FILE_LOADER = 'file_loader'
DATE = 'date'
PASSWORD = 'password'
# for strings, we might want non-default input box sizes:
FLD_LEN = 'fld_len'
PARAMS = 'params'
# sometimes we don't want 'None' as the default in a pick list:
ALL = 'All'

TEST_FLD_DESCRIPS = [
    {
        FLD_NM: 'test field',
        DEFAULT: 'test default',
    }
]

INTERACTIVE_FLD_DESCRIPS = [
    {
        FLD_NM: 'test field',
        QSTN: 'Is this really a question?',
        DEFAULT: 'test default',
    }
]


def get_form_descr(fld_descrips):
    descr = {}
    for fld in fld_descrips:
        if fld[PARAM_TYPE] == QUERY_STR:
            fld_nm = fld[FLD_NM]
            descr[fld_nm] = fld[QSTN]
            if CHOICES in fld:
                descr[fld_nm] += f'\nChoices: {fld[CHOICES]}'
    return descr


def form(fld_descrips):
    print('For optional fields just hit Enter if you do not want a value.')
    print('For fields with a default just hit Enter if you want the default.')
    fld_vals = {}
    for fld in fld_descrips:
        opt = ''
        dflt = ''
        if CHOICES in fld:
            print(f'Options: {fld[CHOICES]}')
        if OPT in fld:
            opt = '(OPTIONAL) '
        if DEFAULT in fld:
            dflt = f'(DEFAULT: {fld["default"]}) '
        # no question means don't ask:
        if QSTN in fld:
            fld_vals[fld[FLD_NM]] = input(f'{dflt}{opt}{fld[QSTN]} ')
            if TYPECAST in fld:
                if fld[TYPECAST] == INT:
                    fld_vals[fld[FLD_NM]] = int(fld_vals[fld[FLD_NM]])
        else:
            fld_vals[fld[FLD_NM]] = ''
        # See if we should fill in default val:
        if DEFAULT in fld and not fld_vals[fld[FLD_NM]]:
            fld_vals[fld[FLD_NM]] = fld["default"]
    return fld_vals


def main():
    result = form(INTERACTIVE_FLD_DESCRIPS)
    print(result)


if __name__ == "__main__":
    main()
