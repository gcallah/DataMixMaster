from backendcore.data.form_filler import (MARKDOWN)

import hmda.aggr_form as aqfrm
import hmda.flds_interface as fldsi
import hmda.flds_descrs as fldsd


def is_bucketed(fld_cols):
    return len(fld_cols) > 1


def get_flds():
    flds = {}

    fld_list = aqfrm.get_query_fld_names()
    fld_list.append(fldsd.YEAR)

    for fld in fld_list:
        fld_cols = fldsi.get_all_col_hdr(fld)
        if not is_bucketed(fld_cols) or fld == fldsd.YEAR:
            flds[fld] = {fldsd.DISP_NAME:
                         fldsi.get_sub_fld(fld, fldsd.DISP_NAME),
                         fldsd.DESCR:
                         fldsi.get_sub_fld(fld, fldsd.DESCR),
                         fldsd.FLD_TYPE:
                         fldsi.get_sub_fld(fld, fldsd.FLD_TYPE)}
        else:
            # NOTE: ALL bucketed aggregates will have their values sent as md
            for sub_fld in fld_cols:
                flds[sub_fld] = {fldsd.DISP_NAME: sub_fld,
                                 fldsd.DESCR:
                                 fldsi.get_sub_fld(fld, fldsd.DESCR),
                                 fldsd.FLD_TYPE:
                                 fldsi.get_sub_fld(fld, fldsd.FLD_TYPE),
                                 fldsd.SUPERSET:
                                 fldsi.get_sub_fld(fld, fldsd.DISP_NAME),
                                 MARKDOWN: True}

    flds[fldsd.YEAR]['sticky'] = 1
    return flds


def main():
    print(get_flds())


if __name__ == '__main__':
    main()
