
"""
A utility for filling in a form in a notebook or
from the command line.
"""
FLD_NM = 'fld_nm'
QSTN = 'question'
OPT = 'optional'
CHOICES = 'choices'
DEFAULT = 'default'


def form(fld_descrips):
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
        fld_vals[fld[FLD_NM]] = input(f'{dflt}{opt}{fld[QSTN]} ')
        # See if we should fill in default val:
        if DEFAULT in fld and not fld_vals[fld[FLD_NM]]:
            fld_vals[fld[FLD_NM]] = fld["default"]
    return fld_vals
