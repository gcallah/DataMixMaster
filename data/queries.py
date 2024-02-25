"""
This is our interface to our api data.
"""
import backendcore.data.db_connect as dbc

QUERIES_COLLECT = 'queries'

# fields
QUERY = 'query'


def fetch_queries():
    """
    Get the user stats for some API.
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    return dbc.select(db_nm, QUERIES_COLLECT)


def fetch_query(query_id: str):
    db_nm = dbc.setup_connection(dbc.API_DB)
    return dbc.fetch_by_id(db_nm, QUERIES_COLLECT, query_id)


def add_query(query: dict):
    """
    We will add query to the collection.
    """
    qry_doc = {QUERY: query}
    db_nm = dbc.setup_connection(dbc.API_DB)
    return dbc.insert_doc(db_nm, QUERIES_COLLECT, qry_doc, with_date=True)


def del_query(query_id: str):
    """
    We will delete a query from the collection.
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    return dbc.del_by_id(db_nm, QUERIES_COLLECT, query_id)
