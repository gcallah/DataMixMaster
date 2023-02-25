
import common.log as lg

import data.apis as db_api
import data.api_stats as astats

import datasource.data_repos.data_repo as repo

import datasource.data_source as dsrc
import datasource.sources.wbank_source as wsrc
import datasource.sources.fred_source as fsrc
import datasource.sources.intrinio_source as isrc
import datasource.sources.ncei_source as nsrc
import datasource.sources.csv_file as csrc
import datasource.sources.csv_url as cusrc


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
}

data_srcs = None


def dsrc_factory(api_info: dict) -> dsrc.DataSource:
    """
    Build the correct type of DataSource based upon its creator.
    """
    creator = api_info.get(dsrc.CREATOR, None)
    if creator not in CREATOR_MAP:
        raise KeyError(f'In dsrc_factory, bad {creator=}')
    created = CREATOR_MAP[creator](api_info)
    if not isinstance(created, dsrc.DataSource):
        print(f'Repo create failed for {api_info[dsrc.API_ID]=}')
        return None
    else:
        return created


class DataSources(repo.Repo):
    """
    We will maintain 3 "indices" here: API_ID, cat_code, and subset.
    That will make querying based on any of these O(1).
    We will also preserve the JSON verion of each ID, for speedy return.
    """
    def __init__(self):
        super().__init__()
        self.json = {}
        self.cats = {}
        self.subsets = {}
        self.load_all()

    def clear(self):
        super().clear()
        self.json = {}

    def insert(self, jdata):
        """
        If API_ID not present, KeyError will be raised.
        We use the factory from above to determine which type
        of DataSource we need.
        """
        dsrc_id = jdata[dsrc.API_ID]
        self.json[dsrc_id] = jdata
        new_dsrc = dsrc_factory(jdata)
        if not new_dsrc:
            return None
        super().insert(dsrc_id, new_dsrc)
        if dsrc.CAT_CODE in jdata:
            self._add_dsrc_to_cat(jdata[dsrc.CAT_CODE],
                                  dsrc_id)
        if dsrc.APISUBSET in jdata:
            for subset in jdata[dsrc.APISUBSET]:
                if jdata[dsrc.APISUBSET][subset]:
                    self._add_dsrc_to_subset(subset, dsrc_id)
        return new_dsrc

    def _add_dsrc_to_cat(self, cat_code, dsrc_id):
        if cat_code not in self.cats:
            self.cats[cat_code] = []
        self.cats[cat_code].append(dsrc_id)

    def _add_dsrc_to_subset(self, subset, dsrc_id):
        if subset not in self.subsets:
            self.subsets[subset] = []
        self.subsets[subset].append(dsrc_id)

    def find(self, cat_code=None, subset=None):
        if cat_code is None and subset is None:
            return self.json
        else:
            ret = self.json.copy()
            for dsrc_id in self.json:
                if cat_code is not None:
                    if cat_code not in self.cats:
                        pass  # unknow cat code? don't filter.
                    else:
                        if dsrc_id not in self.cats[cat_code]:
                            del ret[dsrc_id]
                if subset is not None:
                    if subset not in self.subsets:
                        pass  # unknow subset? don't filter.
                    else:
                        if dsrc_id not in self.subsets[subset]:
                            del ret[dsrc_id]
            return ret

    def load_one(self, doc_id):
        data_src = db_api.fetch_API(doc_id)
        if data_src:
            return self.insert(data_src)
        else:
            return None

    def load_all(self):
        print(f'{repo.LOAD_MSG} data sources')
        data_src_dicts = db_api.fetch_APIs_as_dict()
        for dsrc_id in data_src_dicts:
            try:
                self.insert(data_src_dicts[dsrc_id])
            except Exception as e:
                lg.log_error(f'Error loading {dsrc_id}: {e}')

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


def add_data_source(jdata):
    """
    Adds a data source with no connection to the db.
    (For a user file, for instance.)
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
        return data_srcs.get_doc(dsrc_id).get_freq()
    else:
        return None


def get_ds_start_date(dsrc_id: str) -> dict:
    load_if_needed()
    if dsrc_id in data_srcs:
        return data_srcs.get_doc(dsrc_id).get_start_date()
    else:
        return None


def get_ds_end_date(dsrc_id: str) -> dict:
    load_if_needed()
    if dsrc_id in data_srcs:
        return data_srcs.get_doc(dsrc_id).get_end_date()
    else:
        return None


def get_data_source(api_id: str) -> dict:
    load_if_needed()
    if api_id in data_srcs:
        ret = data_srcs.get_doc(api_id)
        return ret
    else:
        # This branch must attempt a fetch from the db.
        # The data source may have been added since the repo was loaded!
        return load_data_source(api_id)


def get_data_source_json(api_id: str) -> dict:
    ds = get_data_source(api_id)
    if not ds:
        return None
    else:
        return ds.to_json()


def get_data_source_data(api_id: str, data_src=None) -> dict:
    load_if_needed()
    if not data_src:
        data_src = get_data_source(api_id)
    if not data_src:
        return None
    else:
        data = data_src.get_data()
        error = not data
        if not data_src.is_temp_data():
            astats.update_stats_for_api(api_id, error=error)
        return data


def get_data_sources(cat_code=None, subset=None):
    load_if_needed()
    return data_srcs.find(cat_code, subset)


def refresh_all():
    return data_srcs.refresh()


def main():
    print("Interactive test of data source repo load.")
    print(f'{data_srcs=}')
    print(get_data_source_data('206'))


if __name__ == '__main__':
    main()
