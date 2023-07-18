import hmda.flds_interface as fldsi
import hmda.flds_descrs as fldsd


def fetch_flds():
    flds = {}

    for fld in fldsi.get_all_flds():
        flds[fld] = {fldsd.DISP_NAME: fldsd.HMDA_FIELDS[fld][fldsd.DISP_NAME]}

    print(flds)


def main():
    print(fetch_flds())


if __name__ == '__main__':
    main()
