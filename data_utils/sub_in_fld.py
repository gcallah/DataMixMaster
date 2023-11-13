"""
Fix individual fields by replacing substrings of them.
Too much like api_cleaner.py! Should be merged.
This is a mostly hard-coded version of what one day should be a pretty generic
script.
"""

from common.api_consts import API_ID, URL

import api_data.api_query as aqry


def read_recs():
    return aqry.select_APIs({'country': 'DEU'}, proj=[API_ID, URL])


def fix_recs(recs):
    fixed_recs = []
    for rec in recs:
        if rec[API_ID].startswith('GER'):
            print('Found a GER')
            rec['old_api_id'] = rec[API_ID]
            rec[API_ID] = rec[API_ID].replace('GER', 'DEU')
            rec[URL] = rec[URL].replace('GER', 'DEU')
            fixed_recs.append(rec)
    return fixed_recs


def write_recs(fixed_recs):
    for rec in fixed_recs:
        print(f'Updating {rec}')
        aqry.update_api({API_ID: rec['old_api_id']},
                        {API_ID: rec[API_ID], URL: rec[URL]})


def main():
    # read records
    recs = read_recs()
    for rec in recs:
        print(f'{rec=}')
        if rec[API_ID] == 'GER.EN.CLC.MDAT.ZS':
            print(f'{rec=}')
    # perform substitution
    fixed_recs = fix_recs(recs)
    print(f'{fixed_recs=}')
    # write records
    write_recs(fixed_recs)


if __name__ == '__main__':
    main()
