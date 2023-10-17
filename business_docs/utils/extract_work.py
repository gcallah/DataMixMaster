"""
extract_work.py:
    Formats git commit log for client consumption.
"""
import sys


AUTHOR = 'author'
DATE = 'date'
MESSAGE = 'message'

AUTHOR_STR = 'Author: '
DATE_STR = 'Date:   '

AM = 'amanchughtai'
BK = 'bk1nyc'
GC = 'gcallah'
KN = 'mthrndr'
SC = 'seanckaneohe'
SE = 'samuelmebersole'

AUTHOR_MAP = {
    AM: 'Aman Chugtai',
    BK: 'Boaz Kaufman',
    GC: 'Gene Callahan',
    KN: 'Kristian Nikolov',
    SC: 'Sean Callahan',
    SE: 'Sam Ebersole',
}

def is_needed(line: str) -> bool:
    return line != '\n' and not line.startswith('commit')


def read_and_filter(in_file: str) -> list:
    data = []
    with open(in_file, 'r') as file:
        for line in file:
            if is_needed(line):
                line = line.strip()
                data.append(line)
    return data


def author_transform(row: str) -> str:
    trow = row.replace(AUTHOR_STR, '')
    for author in AUTHOR_MAP:
        if author in trow:
            trow = AUTHOR_MAP[author]
    return trow


def transform(data: list) -> list:
    tdata = []
    trow = {}
    for row in data:
        if row.startswith(DATE_STR):
            trow[DATE] = row.replace(DATE_STR, '')
        elif row.startswith(AUTHOR_STR):
            trow[AUTHOR] = author_transform(row)
        else:  # commit message
            trow[MESSAGE] = row.strip()
        if DATE in trow and AUTHOR in trow and MESSAGE in trow:
            # We have the whole enchilada!
            tdata.append(trow)
            trow = {}
    return tdata


def write_data(tdata: list):
    # print(f'Going to write {data=}')
    for row in tdata:
        print(f'{row[DATE]}\t{row[AUTHOR]}\t{row[MESSAGE]}')


def main():
    if len(sys.argv) < 2:
        print('ERROR: Must pass file name to process as arg 1.')
        exit(1)
    in_file = sys.argv[1]
    print(f'Processing commit log: {in_file=}.')
    data = read_and_filter(in_file)
    data = transform(data)
    print(f'{data=}')
    write_data(data)


if __name__ == '__main__':
    main()
