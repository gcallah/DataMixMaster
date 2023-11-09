

from common.api_consts import (
    API_ID, API_SUBSET, CREATOR
)

import common.log as lg
from common.constants import ERROR, SUCCESS

import api_data.api_query as aqry
from api_data.api_query import fetch_API
import api_data.api_stats as astats

import datasource.data_source as dsrc
import datasource.sources.wbank_source as wsrc
import datasource.sources.fred_source as fsrc
import datasource.sources.intrinio_source as isrc
import datasource.sources.ncei_source as nsrc
import datasource.sources.csv_file as csrc
import datasource.sources.csv_url as cusrc
import datasource.sources.dmm_source as dmsrc


"""
Here we use the factory pattern to create the sub-class of DataSource
we need based on the CREATOR field in the api_info.
"""
CREATOR_MAP = {
    None: dsrc.DataSource,
    dsrc.DATASOURCE: dsrc.DataSource,
    nsrc.NCEI: nsrc.NceiSource,
    fsrc.FRED: fsrc.FredSource,
    isrc.INTRIN: isrc.IntrinSource,
    wsrc.WBANK: wsrc.WBankSource,
    csrc.CSVFILE: csrc.CsvFileSource,
    cusrc.CSVURL: cusrc.CsvUrlSource,
    dmsrc.DMM_CREATOR: dmsrc.DMMSource
}

data_srcs = None


def set_dsrc_repo(new_repo):
    global data_srcs
    data_srcs = new_repo


def dsrc_factory(api_info: dict) -> dsrc.DataSource:
    """
    Build the correct type of DataSource based upon its creator.
    """
    creator = api_info.get(CREATOR, None)
    if creator not in CREATOR_MAP:
        raise KeyError(f'In dsrc_factory, bad {creator=}')
    created = CREATOR_MAP[creator](api_info)
    if not isinstance(created, dsrc.DataSource):
        print(f'Repo create failed for {api_info[API_ID]=}')
        return None
    else:
        return created


class DataSources():
    """
    We will maintain 2 "indices" here: API_ID and subset.
    That will make querying based on any of these O(1).
    We will also preserve the JSON verion of each ID, for speedy return.
    """
    def __init__(self):
        self.dsrcs = {}
        self.json = {}
        self.subsets = {}
        self.load_all()

    def __str__(self):
        return f'Repo JSON: {self.json}'

    def __repr__(self):
        return str(self)

    def __len__(self):
        return len(self.dsrcs)

    def __contains__(self, dsrc_id):
        return dsrc_id in self.dsrcs

    def remove(self, dsrc_id):
        try:
            del self.dsrcs[dsrc_id]
            return SUCCESS
        except KeyError:
            return ERROR

    def clear(self):
        print('Clearing data source cache.')
        self.dsrcs.clear()
        self.json = {}

    def refresh(self):
        self.clear()
        self.load_all()

    def is_loaded(self):
        """
        We are assuming we never have a repo of size 0!
        """
        return len(self.dsrcs) > 0

    def insert(self, jdata):
        """
        If API_ID not present, KeyError will be raised.
        We use the factory from above to determine which type
        of DataSource we need.
        """
        dsrc_id = jdata[API_ID]
        self.json[dsrc_id] = jdata
        new_dsrc = dsrc_factory(jdata)
        if not new_dsrc:
            return None
        self.dsrcs[dsrc_id] = new_dsrc
        if API_SUBSET in jdata:
            for subset in jdata[API_SUBSET]:
                if jdata[API_SUBSET][subset]:
                    self._add_dsrc_to_subset(subset, dsrc_id)
        return new_dsrc

    def _add_dsrc_to_subset(self, subset, dsrc_id):
        if subset not in self.subsets:
            self.subsets[subset] = []
        self.subsets[subset].append(dsrc_id)

    def load_one(self, dsrc_id):
        data_src = fetch_API(dsrc_id)
        if data_src:
            return self.insert(data_src)
        else:
            print(f'{dsrc_id} not found in load_one()')
            return None

    def load_all(self):
        print('Loading data sources')
        data_src_dicts = aqry.fetch_dict()
        for dsrc_id in data_src_dicts:
            try:
                self.insert(data_src_dicts[dsrc_id])
            except Exception as e:
                lg.log_error(f'Error loading {dsrc_id}: {e}')

    def get_subset(self, subset):
        if subset not in self.subsets:
            return {}
        else:
            ret = self.json.copy()
            for dsrc_id in self.json:
                if dsrc_id not in self.subsets[subset]:
                    del ret[dsrc_id]
            return ret

    def fetch_by_code(self, dsrc_id):
        return self.dsrcs.get(dsrc_id, None)

    def to_json(self):
        return self.json


def load_repos():
    """
    Load all repos for this module.
    """
    global data_srcs
    data_srcs = DataSources()
    return data_srcs


def clear_repos():
    global data_srcs
    data_srcs = None


def repos_are_loaded():
    if not data_srcs:
        return False
    else:
        return data_srcs.is_loaded()


def delete(dsrc_id):
    if repos_are_loaded():
        return data_srcs.remove(dsrc_id)
    return ERROR


def add(jdata):
    """
    Adds a data source with no connection to the db.
    (For a user file, for instance, or for testing,
     or to add to repo after 'Add a data source'.)
    """
    load_if_needed()
    return data_srcs.insert(jdata)


def load_data_source(dsrc_id):
    """
    Loads a data source from the db.
    """
    load_if_needed()
    return data_srcs.load_one(dsrc_id)


def load_if_needed():
    if not data_srcs:
        load_repos()


def get_ds_freq(dsrc_id: str) -> dict:
    load_if_needed()
    if dsrc_id in data_srcs:
        return data_srcs.fetch_by_code(dsrc_id).get_freq()
    else:
        return None


def get_ds_start_date(dsrc_id: str) -> dict:
    load_if_needed()
    if dsrc_id in data_srcs:
        return data_srcs.fetch_by_code(dsrc_id).get_start_date()
    else:
        return None


def get_ds_end_date(dsrc_id: str) -> dict:
    load_if_needed()
    if dsrc_id in data_srcs:
        return data_srcs.fetch_by_code(dsrc_id).get_end_date()
    else:
        return None


def get_data_source(dsrc_id: str) -> dict:
    load_if_needed()
    if dsrc_id in data_srcs:
        ret = data_srcs.fetch_by_code(dsrc_id)
        return ret
    else:
        # This branch must attempt a fetch from the db.
        # The data source may have been added since the repo was loaded!
        return load_data_source(dsrc_id)


def get_data_source_json(dsrc_id: str) -> dict:
    ds = get_data_source(dsrc_id)
    if not ds:
        return None
    else:
        return ds.to_json()


def get_data_source_data(dsrc_id: str, data_src=None) -> dict:
    load_if_needed()
    if not data_src:
        data_src = get_data_source(dsrc_id)
    if not data_src:
        return None
    else:
        data = data_src.get_data()
        error = not data
        if not data_src.is_temp_data():
            astats.update_stats_for_api(dsrc_id, error=error)
        return data


def get_data_sources(subset=None):
    load_if_needed()
    if subset is None:
        return data_srcs.to_json()
    else:
        return data_srcs.get_subset(subset)


def refresh_all():
    return data_srcs.refresh()


def main():
    print("Interactive test of data source repo load.")
    print(f'{data_srcs=}')
    print(get_data_source_data('206'))


if __name__ == '__main__':
    main()
