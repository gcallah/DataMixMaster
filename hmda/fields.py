"""
fields.py: manages HMDA fields.
"""
from copy import deepcopy

from common.form_filler import CHOICES

from hmda.fields_descr import FIELDS, DISP_NAME, DESCR, LOW_VAL, HI_VAL


def get_flds():
    return FIELDS


def get_disp_name(fld_nm):
    ret = ''
    fld = FIELDS.get(fld_nm, None)
    if fld:
        ret = fld[DISP_NAME]
    return ret


def get_full_choices_dict(fld_nm: str) -> dict:
    if fld_nm in FIELDS:
        return FIELDS[fld_nm][CHOICES]
    else:
        return None


def get_choices(fld_nm: str) -> dict:
    """
    For dropdowns for choices.
    """
    choices = {}
    if fld_nm in FIELDS:
        choices = deepcopy(get_full_choices_dict(fld_nm))
        for key in choices:
            choices[key] = choices[key][DESCR]
    return choices


def get_choice(fld_nm, choice):
    return FIELDS[fld_nm][CHOICES][choice]


def get_choice_descr(fld_nm, choice):
    choice_dict = get_choice(fld_nm, choice)
    return choice_dict[DESCR]


def get_col_hrd_nm(fld_nm, choice):
    return f'{get_disp_name(fld_nm)}: {get_choice_descr(fld_nm, choice)}'


def is_valid_choice(fld_nm, choice) -> bool:
    return choice in get_choices(fld_nm)


def is_range_fld(fld_nm):
    """
    If ANY value is a range, all must be.
    """
    choices = get_full_choices_dict(fld_nm)
    for choice in choices:
        # we could just as well check for HI_VAL!
        if LOW_VAL in choices[choice]:
            return True
    return False


def get_low_val(fld_nm, choice):
    if is_range_fld(fld_nm):
        choice = int(choice)
        return get_choice(fld_nm, choice)[LOW_VAL]
    else:
        return None


def get_high_val(fld_nm, choice):
    if is_range_fld(fld_nm):
        choice = int(choice)
        return get_choice(fld_nm, choice)[HI_VAL]
    else:
        return None
