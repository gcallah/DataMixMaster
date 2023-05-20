
"""
Interface to the Area Median Income data store.
"""

import data.db_connect as dbc
from ami.fields import (  # noqa F401
    YEAR, FIPS, COUNTY, AMI, STATE
)

AMI_DB = dbc.HMDA_DB
AMI_COLLECT = 'ami'

SUCCESS = 0
AMI_EXISTS = -1
AMI_DOESNT_EXIST = -2


def fetch_ami(fips: str):
    """
    Category fips must be unique in our db, so we can fetch a unique
    record based on just the fips.
    """
    db_nm = dbc.setup_connection(AMI_DB)
    return dbc.fetch_one(db_nm, AMI_COLLECT,
                         filters={FIPS: fips})


def ami_as_dict(ami):
    return {FIPS: ami[FIPS],
            COUNTY: ami[COUNTY]}


def fetch_amis():
    """
    Fetch all AMIs: returns a list.
    """
    db_nm = dbc.setup_connection(AMI_DB)
    raw_ami_list = dbc.fetch_all(db_nm, AMI_COLLECT,
                                 sort=dbc.ASC, sort_fld=COUNTY)
    filt_ami_list = []
    for ami in raw_ami_list:
        filt_ami_list.append(ami_as_dict(ami))
    return filt_ami_list


def create_ami(fips: str, county: str, state: str):
    """
    Creates a new AMI.

    If an ami already has the given fips, return AMI_EXISTS.
    Otherwise, return SUCCESS
    """
    db_nm = dbc.setup_connection(AMI_DB)
    if ami_exists(fips):
        return AMI_EXISTS
    else:
        return dbc.insert_doc(db_nm, AMI_COLLECT, {FIPS: fips, COUNTY: county,
                                                   STATE: state})


def del_ami(fips: str):
    """
    Deletes a AMI.
    If the AMI fips doesn't exist,
        return AMI_DOESNT_EXIST.
    Otherwise, return SUCCESS
    """
    db_nm = dbc.setup_connection(AMI_DB)
    if not ami_exists(fips):
        return AMI_DOESNT_EXIST
    else:
        dbc.del_one(db_nm, AMI_COLLECT, {FIPS: fips})
        return SUCCESS


def ami_exists(fips: str):
    """
    Is a AMI with this fips already in the AMI DB?
    Returns True if so, else False.
    """
    return fetch_ami(fips) is not None
