"""
flds_interface.py: manages HMDA fields.
"""
from copy import deepcopy

from common.form_filler import CHOICES

from hmda.flds_descrs import FIELDS, DISP_NAME, DESCR, LOW_VAL, HI_VAL


def get_flds():
    return FIELDS


def get_fld_names() -> list:
    return list(FIELDS.keys())


def get_disp_name(fld_nm):
    ret = ''
    fld = FIELDS.get(fld_nm, None)
    if fld:
        ret = fld.get(DISP_NAME, fld_nm)
    return ret


def get_full_choices_dict(fld_nm: str) -> dict:
    if fld_nm in FIELDS:
        return FIELDS[fld_nm].get(CHOICES, {})
    else:
        return None


def get_choices(fld_nm: str) -> dict:
    """
    For dropdowns for choices.
    """
    choices = {}
    if fld_nm in FIELDS:
        # we do a deepcopy so we don't change values in FIELDS!
        choices = deepcopy(get_full_choices_dict(fld_nm))
        for key in choices:
            choices[key] = choices[key][DESCR]
    return choices


def get_choice(fld_nm, choice):
    if is_range_fld(fld_nm):
        print(f'{choice=}')
    return FIELDS[fld_nm][CHOICES][choice]


def get_choice_descr(fld_nm, choice):
    choice_dict = get_choice(fld_nm, choice)
    return choice_dict.get(DESCR, choice)


COL_HDR_NAME_MEMOS = {
}


def get_col_hdr_nm(fld_nm, choice):
    global COL_HDR_NAME_MEMOS
    if (fld_nm, choice) in COL_HDR_NAME_MEMOS:
        return COL_HDR_NAME_MEMOS[(fld_nm, choice)]
    else:
        name = f'{get_disp_name(fld_nm)}: {get_choice_descr(fld_nm, choice)}'
        COL_HDR_NAME_MEMOS[(fld_nm, choice)] = name
        return name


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


def get_range_choice(fld_nm, choice):
    if is_range_fld(fld_nm):
        ranges = list(get_choices(fld_nm).keys())
        print(ranges)
        for curr_range in ranges:
            if choice == "NA":
                return None
            if (choice < get_high_val(fld_nm, curr_range)):
                return curr_range
    else:
        return None


def main():
    for fld_nm in get_fld_names():
        print(f'{fld_nm=}')
        for choice in get_choices(fld_nm):
            print(f'{get_col_hdr_nm(fld_nm, choice)}')


if __name__ == '__main__':
    main()
