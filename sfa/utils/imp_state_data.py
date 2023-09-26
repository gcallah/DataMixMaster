import sys
import csv


DATA_LOC = 'raw_data'
EXT = 'csv'
FIRST_YR_COL = 1
BAD_YR_PART = 'Q4_'
STATE_COL = 0


def extract_data(file_nm, col_hrd_line):
    data = []
    row_num = 0
    with open(file_nm, 'r') as file:
        for row in csv.reader(file):
            if row_num >= col_hrd_line:
                data.append(row)
            row_num += 1
    return data


def clean_year(raw_year):
    year = raw_year.strip()
    year = year.replace(BAD_YR_PART, '')
    return year


def extract_years(col_hdrs):
    years = []
    for col_num, year in enumerate(col_hdrs):
        if col_num >= FIRST_YR_COL:
            years.append(clean_year(year))
    return years


def clean_state(state):
    return state.strip()


def clean_data(data):
    data = data.strip()
    data = data.replace(',', '')
    return int(data)


def transform_data(data):
    """
    We want rows of [state, year, data].
    """
    tdata = []
    col_hdrs = data[0]
    years = extract_years(col_hdrs)
    print(f'{years=}')
    del data[0]  # get rid of header row.
    for state_data in data:
        state = clean_state(state_data[STATE_COL])
        del state_data[STATE_COL]
        for year, data in enumerate(state_data):
            if data:
                data = clean_data(data)
            else:
                data = 0
            new_rec = [state, years[year], data]
            tdata.append(new_rec)
    return tdata


def print_data(data):
    for row in data:
        print(row)


def main():
    if len(sys.argv) < 3:
        print('Must pass file to import and col header line.')
        exit(1)
    imp_file = f'{DATA_LOC}/{sys.argv[1]}.{EXT}'
    col_hrd_line = int(sys.argv[2])
    print(f'Going to process {imp_file}')
    data = extract_data(imp_file, col_hrd_line)
    print_data(data)
    data = transform_data(data)
    print_data(data)


if __name__ == '__main__':
    main()
