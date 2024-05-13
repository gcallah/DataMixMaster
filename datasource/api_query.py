"""
We are trying to eliminate this module.
"""
import api_data.api_query as aqry


def delete(dsrc_id):
    return aqry.delete(dsrc_id)


def add(jdata):
    """
    Adds a data source with no connection to the db.
    (For a user file, for instance, or for testing,
     or to add to repo after 'Add a data source'.)
    """
    return aqry.add(jdata)


def get_ds_freq(dsrc_id: str) -> dict:
    return aqry.get_ds_freq(dsrc_id)


def get_ds_start_date(dsrc_id: str) -> dict:
    return aqry.get_ds_start_date(dsrc_id)


def get_ds_end_date(dsrc_id: str) -> dict:
    return aqry.get_ds_end_date(dsrc_id)


def get_data_source(dsrc_id: str) -> dict:
    return aqry.fetch_by_key(dsrc_id)


def get_data_source_json(dsrc_id: str) -> dict:
    """
    This already is a dict under new regime.
    """
    return get_data_source(dsrc_id)


def get_data_source_data(dsrc_id: str, data_src=None) -> dict:
    return aqry.get_data_source_data(dsrc_id, data_src)


def main():
    """
    This module should disappear!
    """
    pass


if __name__ == '__main__':
    main()
