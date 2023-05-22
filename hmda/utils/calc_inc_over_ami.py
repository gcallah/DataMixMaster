"""
Calculate income / AMI for one state and one year.
"""
import sys

import data.db_connect as dbc

import datasource.data_repos.state_repo as srepo

import ami.ami_query as aqry

import hmda.flds_interface as flds_int
import hmda.flds_descrs as fldsd

MAND_ARGS = 2
USAGE = 'calc_inc_over_ami [year] [state]'
YEAR_ARG = 1
STATE_ARG = 2
YEAR_LEN = 4


def calc(year: int, state: str):
    """
    Calcs income / AMI for all HMDA data.
    """
    client = dbc.connectDB()




def main():
    if len(sys.argv) < MAND_ARGS + 1:
        print(USAGE)
        exit(1)
    year = sys.argv[YEAR_ARG]
    assert len(year) == YEAR_LEN
    year = int(year)
    state = sys.argv[STATE_ARG]
    assert srepo.state_exists(state)
    calc(year, state)


if __name__ == '__main__':
    main()
