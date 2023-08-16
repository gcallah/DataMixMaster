"""
Some common functions dealing with our data caches.
The actual caches appear in the modules dealing with the relevant data entity.
"""


def list_to_dict(key, recs: list, del_key=False) -> dict:
    """
    Sometimes it is more convenient to have a dictionary
    than a list!
    """
    new_dict = {}
    for rec in recs:
        new_dict[rec[key]] = rec
        if del_key:
            del rec[key]
    return new_dict


def fetch_by_fld_val(fld_nm: str,
                     val: str,
                     data_set: dict,
                     test_membership=False) -> dict:
    """
    test_membership is for when we have a list of values.
    """
    recs_by_fld = {}
    for key in data_set:
        rec = data_set[key]
        if test_membership:
            if val in rec.get(fld_nm, []):
                recs_by_fld[key] = rec
        else:
            if val == rec.get(fld_nm, None):
                recs_by_fld[key] = rec
    return recs_by_fld


def get_choices(recs: list, key_nm: str, val_nm: str):
    choices = {}
    for rec in recs:
        choices[rec[key_nm]] = rec[val_nm]
    return choices


def get_fld(recs: dict, key_val, fld_nm: str):
    rec = recs.get(key_val)
    if rec is None:
        return None
    else:
        return rec.get(fld_nm)
