"""
flds_interface.py: manages HMDA fields.
"""
from copy import deepcopy

from common.form_filler import CHOICES

from hmda.flds_descrs import (  # noqa F401
    FIELDS, DISP_NAME, DESCR, LOW_VAL, HI_VAL,
    RACE, TEST_RACE,
)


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
    return FIELDS[fld_nm][CHOICES][choice]


def get_choice_descr(fld_nm, choice):
    choice_dict = get_choice(fld_nm, choice)
    return choice_dict.get(DESCR, choice)


COL_HDR_NAME_MEMOS = {
}


REV_COL_HDR_LOOKUP = {
}


def fill_rev_lookups():
    if len(REV_COL_HDR_LOOKUP) == 0:
        for fld_nm in get_flds():
            for choice in get_choices(fld_nm):
                col_hdr = get_col_hdr(fld_nm, choice)
                REV_COL_HDR_LOOKUP[col_hdr] = (fld_nm, choice)


def col_hdr_rev_lookup(col_hdr: str) -> tuple:
    return REV_COL_HDR_LOOKUP.get(col_hdr, (None, None))


def get_col_hdr(fld_nm, choice):
    global COL_HDR_NAME_MEMOS
    if (fld_nm, choice) in COL_HDR_NAME_MEMOS:
        return COL_HDR_NAME_MEMOS[(fld_nm, choice)]
    else:
        name = f'{get_disp_name(fld_nm)}: {get_choice_descr(fld_nm, choice)}'
        COL_HDR_NAME_MEMOS[(fld_nm, choice)] = name
        return name


def get_all_col_hdr(fld_nm):
    hdrs = []
    for choice in get_choices(fld_nm):
        hdrs.append(get_col_hdr(fld_nm, choice))
    return hdrs


def is_valid_choice(fld_nm, choice) -> bool:
    return choice in get_choices(fld_nm)


def is_range_fld(fld_nm):
    """
    If ANY value is a range, all must be.
    """
    choices = get_full_choices_dict(fld_nm)
    if choices:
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
        for curr_range in ranges:
            if type(choice) == str:
                return None
            if choice <= get_high_val(fld_nm, curr_range):
                return curr_range
    return None


fill_rev_lookups()


def main():
    for fld_nm in get_fld_names():
        print(f'{fld_nm=}')
        for choice in get_choices(fld_nm):
            print(f'{get_col_hdr(fld_nm, choice)}')
    print(f'{REV_COL_HDR_LOOKUP=}')


if __name__ == '__main__':
    main()
