"""
A utility to check the validity of our API collection.
"""
import sys
import time

from common.api_consts import API_ID

import api_data.api_query as aqry

import report.create_report as crpt
import report.data_set as ds


def fetch_dsrcs() -> list:
    # we can just fetch one for testing:
    res = [ aqry.fetch_API('ZWE.SH.STA.OWAD.ZS') ]
    print(f'{res=}')
    # res = aqry.fetch_API_IDs()
    dsrcs = []
    for rec in res:
        dsrcs.append(rec[API_ID])
    return dsrcs


def check_dsrcs(dsrcs: list):
    limit = 100000  # we can run just some of 'em if we want to!
    i = 0
    for dsrc_id in dsrcs:
        print(f'Processing the data source {i}; {dsrc_id=}')
        time.sleep(.4)  # to avoid get rate limited by sources
        i += 1
        if i > limit:
            break
        dset = None
        try:
            dset = crpt.fetch_data([dsrc_id], '', '', '', '')
            if not isinstance(dset, ds.DataSet):
                print(f'{dsrc_id=} failed; reason unknown', file=sys.stderr)
            end_date = dset.get_end_date()
            print(f'{dset=}')
            if end_date is not None:
                print(f'{end_date=}')
        except Exception as e:
           print(f'{dsrc_id=} failed for reason "{e}"', file=sys.stderr)


def main():
    dsrcs = fetch_dsrcs()
    # print(dsrcs)
    check_dsrcs(dsrcs)


if __name__ == '__main__':
    main()
