"""
Some common functions dealing with our data caches.
The actual caches appear in the modules dealing with the relevant data entity.
"""


def fetch_by_fld_val(fld_nm: str,
                     val: str,
                     data_set: dict,
                     test_membership=False) -> dict:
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
