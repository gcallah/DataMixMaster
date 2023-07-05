import csv


FLD_NUM = 0
FLD_NAME = 1
DATA_TYPE = 3


def is_header(row):
    try:
        i = int(row[FLD_NUM])
        return False
    except ValueError:
        return True


def read_file(filenm):
    flds = []
    with open(filenm, newline='') as csvfile:
        fld_reader = csv.reader(csvfile)
        for row in fld_reader:
            if is_header(row):
                continue
            flds.append(row)
    return flds


def replace_chars(fld_nm):
    name = fld_nm
    name = name.replace('Key field. ', '')
    name = name.replace(' - ', '_')
    name = name.replace(' $', '_')
    name = name.replace('-$', '_')
    name = name.replace(', ', '_')
    name = name.replace(' ', '_')
    name = name.replace(',', '_')
    name = name.replace('.', '_')
    name = name.replace('$', '_')
    name = name.replace('-', '_')
    return name


def add_type(fld_nm, census_type, row_num):
    if census_type == 'AN':
        fld_nm += '.string()'
    elif census_type in ['N', 'n']:
        fld_nm += '.auto()'
    elif 'Decimal' in census_type:
        fld_nm += '.double()'
    else:
        print(f'Uknown field type in row {row_num}: {census_type=}')
        exit(1)
    return fld_nm


flds_seen = {}

def seen_fld(fld_nm):
    if fld_nm in flds_seen:
        flds_seen[fld_nm] += 1
        fld_nm += str(flds_seen[fld_nm])
    else:
        flds_seen[fld_nm] = 1
    return fld_nm


def cleanup(flds):
    clean_flds = []
    for fld in flds:
        fld_nm = fld[FLD_NAME]
        fld_nm = seen_fld(fld_nm)
        name = replace_chars(fld_nm)
        name = add_type(name, fld[DATA_TYPE], fld[FLD_NUM])
        clean_flds.append(name)
    return clean_flds


def main():
    flds = read_file('../raw_data/FFIEC_Census_File_Definitions.csv')
    flds = cleanup(flds)
    for fld in flds:
        print(fld)


if __name__ == '__main__':
    main()
