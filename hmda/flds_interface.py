"""
flds_interface.py: manages HMDA fields.
"""
import copy

import common.fields as cflds

from hmda.flds_descrs import (  # noqa F401
    HMDA_FIELDS, DISP_NAME, DESCR, LOW_VAL, HI_VAL,
    RACE, TEST_RACE, AGGR, COLLEC_TYPE, DB_NAME,
)


def get_all_flds():
    return copy.deepcopy(HMDA_FIELDS)


def get_full_fld(fld):
    return get_all_flds().get(fld, None)


def get_collec_type(full_fld):
    return full_fld.get(COLLEC_TYPE, False)


def get_sub_fld(fld, sub_fld):
    full_fld = get_full_fld(fld)
    try:
        return full_fld[sub_fld]
    except KeyError:
        print(f'The subfield {sub_fld} is not present in {fld}.')


def is_aggr_fld_type(full_fld):
    if (get_collec_type(full_fld) == AGGR):
        return True
    else:
        return False


def get_raw_flds():
    all_flds = get_all_flds()
    flds_for_del = []
    for fld in all_flds:
        if (is_aggr_fld_type(get_full_fld(fld))):
            flds_for_del.append(fld)

    for fld in flds_for_del:
        del all_flds[fld]

    return all_flds


def get_fld_names() -> list:
    return cflds.get_fld_names(HMDA_FIELDS)


def get_disp_name(fld_nm):
    return cflds.get_disp_name(HMDA_FIELDS, fld_nm)


def get_full_choices_dict(fld_nm: str) -> dict:
    return cflds.get_full_choices_dict(HMDA_FIELDS, fld_nm)


def get_choices(fld_nm: str) -> dict:
    """
    For dropdowns for choices.
    """
    return cflds.get_choices(HMDA_FIELDS, fld_nm)


def get_choice(fld_nm: str, choice):
    return cflds.get_choice(HMDA_FIELDS, fld_nm, choice)


def get_choice_descr(fld_nm: str, choice):
    return cflds.get_choice_descr(HMDA_FIELDS, fld_nm, choice)


def is_valid_choice(fld_nm, choice) -> bool:
    return cflds.is_valid_choice(HMDA_FIELDS, fld_nm, choice)


def is_range_fld(fld_nm):
    """
    If ANY value is a range, all must be.
    """
    return cflds.is_range_fld(HMDA_FIELDS, fld_nm)


def get_low_val(fld_nm, choice):
    return cflds.get_low_val(HMDA_FIELDS, fld_nm, choice)


def get_high_val(fld_nm, choice):
    return cflds.get_high_val(HMDA_FIELDS, fld_nm, choice)


def get_range_choice(fld_nm, choice):
    return cflds.get_range_choice(HMDA_FIELDS, fld_nm, choice)


COL_HDR_NAME_MEMOS = {}

DB_NAME_MEMOS = {}

REV_COL_HDR_LOOKUP = {}

DB_NM_COL_HDR_LOOKUP = {}


def fill_rev_lookups():
    if len(REV_COL_HDR_LOOKUP) == 0:
        for fld_nm in get_all_flds():
            for choice in get_choices(fld_nm):
                col_hdr = get_col_hdr(fld_nm, choice)
                REV_COL_HDR_LOOKUP[col_hdr] = (fld_nm, choice)


REV_FLD_NM = 0
REV_FLD_VAL = 1


def col_hdr_rev_lookup(col_hdr: str) -> tuple:
    return REV_COL_HDR_LOOKUP.get(col_hdr, (None, None))


def is_bucketed_aggr(col_hdr):
    return col_hdr_rev_lookup(col_hdr) != (None, None)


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
    choices = get_choices(fld_nm)

    if (len(choices) == 0):
        # Attempting to use field name as the header if no choices available
        return [fld_nm]
    else:
        for choice in get_choices(fld_nm):
            hdrs.append(get_col_hdr(fld_nm, choice))
        return hdrs


def nameify_string(name):
    for char in ' /:':
        name = name.replace(char, '_')
    return name.lower()


def get_db_name(fld_nm, choice):
    global DB_NAME_MEMOS
    if (fld_nm, choice) in DB_NAME_MEMOS:
        return DB_NAME_MEMOS[(fld_nm, choice)]
    else:
        name = get_sub_fld(fld_nm, DB_NAME) + '_' + nameify_string(str(choice))
        DB_NAME_MEMOS[(fld_nm, choice)] = name
        DB_NM_COL_HDR_LOOKUP[name] = get_col_hdr(fld_nm, choice)
        return name


def get_all_db_name(fld_nm):
    if (is_aggr_fld_type(get_full_fld(fld_nm))):
        return [fld_nm]
    else:
        choices = get_choices(fld_nm)
        db_names = []
        for choice in choices:
            db_names.append(get_db_name(fld_nm, choice))
        return db_names


def get_col_hdr_from_db_nm(name):
    return DB_NM_COL_HDR_LOOKUP.get(name, name)


def is_valid_fld(fld_nm):
    if fld_nm in get_all_flds():
        return True
    else:
        return False


def is_valid_flds(fld_nms):
    for fld in fld_nms:
        if not is_valid_fld(fld):
            raise ValueError(f'Invalid field: {fld}')
    return True


fill_rev_lookups()


def main():
    get_raw_flds()


if __name__ == '__main__':
    main()
