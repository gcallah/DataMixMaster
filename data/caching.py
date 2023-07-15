

def fetch_by_fld_val(fld_nm: str,
                     val: str,
                     data_set: dict,
                     use_in: False) -> dict:
    recs_by_fld = {}
    for key in data_set:
        rec = data_set[key]
        if val in rec[fld_nm]:
            recs_by_fld[key] = rec
    return recs_by_fld
