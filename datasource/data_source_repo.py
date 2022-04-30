
import data.apis as db_api
import datasource.data_repo as repo

import datasource.data_source as dsrc


class DataSources(repo.Repo):
    def __init__(self):
        super().__init__()
        self.load_all()

    def insert(self, data_src):
        if not isinstance(data_src, dsrc.DataSource):
            raise TypeError('Invalid type for data source repo: '
                            + f'{type(data_src)=}')
        else:
            super().insert(data_src.get_id(), data_src)

    def load_all(self):
        print('In DataSources load all')
        data_srcs = db_api.fetch_APIs_as_dict()
        for dsrc_id in data_srcs:
            self.insert(dsrc.DataSource(data_srcs[dsrc_id]))


data_srcs = DataSources()


def get_data_source_by_id(api_id: str, repo=data_srcs) -> dict:
    if api_id in repo:
        return repo.get_doc(api_id)
    else:
        # this branch must attempt a fetch from the db.
        return None


def main():
    print("Interactive test of data source repo load.")
    print(f'{data_srcs=}')


if __name__ == '__main__':
    main()
