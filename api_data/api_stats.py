"""
This is our interface to stats for our api data.
"""
import backendcore.data.db_connect as dbc

import api_data.api_query as aqry

SUCCESS = aqry.SUCCESS

API_STATS_COLLECT = 'api_stats'

# fields
API_ID = aqry.API_ID
FETCHES = 'fetches'
ERRORS = 'errors'
CONSEC_ERRORS = 'consec_errors'


def fetch_API_stats():
    """
    Get the user stats for some API.
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    return dbc.select(db_nm, API_STATS_COLLECT)


def new_stats_dict(api_id: str):
    return {API_ID: api_id, FETCHES: 0, ERRORS: 0, CONSEC_ERRORS: 0}


def stats_exist_for_api(api_id: str):
    db_nm = dbc.setup_connection(dbc.API_DB)
    return dbc.select(db_nm, API_STATS_COLLECT, filters={API_ID: api_id})


def add_stats_for_api(api_id: str):
    """
    We will add a new API to the stats with all zero counts.
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    if not aqry.api_exists(api_id):
        raise ValueError(f"Can't add stats for non-existent API {api_id}")
    if stats_exist_for_api(api_id):
        raise ValueError(f"Can't insert duplicate stats for {api_id}")
    return dbc.insert_doc(db_nm, API_STATS_COLLECT, new_stats_dict(api_id))


def fetch_stats_for_api(api_id: str):
    db_nm = dbc.setup_connection(dbc.API_DB)
    return dbc.fetch_one(db_nm, API_STATS_COLLECT, {API_ID: api_id})


def update_stats_for_api(api_id: str, error=False):
    """
    We will update an API's stats.
    If it has no stats, add them to the DB.
    Always increment access count.
    If error is True, update both error counts.
    If error is False, zero out consecutive errors.
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    prev_totals = fetch_stats_for_api(api_id)
    if not prev_totals:
        # first time: create stats, then update them.
        add_stats_for_api(api_id)
        prev_totals = fetch_stats_for_api(api_id)
    update_dict = {}
    update_dict[FETCHES] = prev_totals[FETCHES] + 1
    if error:
        update_dict[ERRORS] = prev_totals[ERRORS] + 1
        update_dict[CONSEC_ERRORS] = prev_totals[CONSEC_ERRORS] + 1
    else:
        update_dict[CONSEC_ERRORS] = 0
    return dbc.update_doc(db_nm, API_STATS_COLLECT,
                          {API_ID: api_id}, update_dict)


def del_stats_for_api(api_id: str):
    """
    We will delete an API from the stats.
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    return dbc.del_one(db_nm, API_STATS_COLLECT, {API_ID: api_id})
