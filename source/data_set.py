import json
import pandas as pd

NAME = 'name'


class DataSet(object):
    """
    This class holds our representation of a data set,
    which *may* be from an api, or might be created
    by us.
    """

    def __init__(self, api=None, resp=None, name=None, descr=None):
        """
        Init a DataSet with an api and a response.
        We might be collecting the class members in a different way.
        (Please explain above comment.)
        """
        if api is not None:
            self.name = api.get(NAME)
            self.descr = api.get('descr')

            self.dtype = api.get('dtype')
            self.stype = api.get('stype')

            self.our_hdrs = None
            self.api_resp_hdrs = None

            self.col_names = ColGetter.get_col_names(api, resp)
            self.data = DataGetter.get(api, resp, self.col_names)
        else:
            self.name = name
            self.descr = descr
            self.dtype = None
            self.stype = None
            self.our_hdrs = None
            self.api_resp_hdrs = None
            self.col_names = None
            self.data = None

    def __len__(self):
        """
        This should return the len of our data.
        """
        if self.data is None:
            return 0
        else:
            return len(self.data)

    def __str__(self):
        return self.name

    def __repr__(self):
        return json.dumps(self.to_json(), indent=4)

    def to_json(self):
        return dict(
            name=self.name,
            descr=self.descr,

            dtype=self.dtype,
            stype=self.stype,

            api_resp_hdrs=self.api_resp_hdrs,
            our_hdrs=self.our_hdrs,

            col_names=self.col_names,
            data=self.data_to_json(),
        )

    def data_to_json(self):
        """
        Turn our data field into JSON form.
        """
        if isinstance(self.data, pd.DataFrame):
            return self.data.to_dict('list')

        return self.data


class ColGetter:
    @classmethod
    def get_col_names(cls, api, resp):
        path = api.get('col_hdr_path')
        kind = api.get('col_hdr_kind')
        if path is None or kind is None:
            return None

        col_stuff = cls._traverse(resp.json(), path)

        return cls._extract(col_stuff, kind)

    @classmethod
    def _traverse(cls, resp_json, path):
        x = resp_json
        for p in path:
            x = x[p]
        return x

    @classmethod
    def _extract(cls, col_stuff, kind):
        col_names = []
        if kind == 'separate list':
            for element in col_stuff:
                col_names.append(element)
        elif kind in ('key', 'first data element'):
            fst_entry = col_stuff[0]
            for key in fst_entry:
                col_names.append(key)
        else:
            raise Exception(f"Unknown col_hdr_kind: {kind}.")

        return col_names


class DataGetter:
    @classmethod
    def get(cls, api, resp, col_names):
        path = api.get('data_path')
        kind = api.get('data_kind')
        if path is None or kind is None:
            return resp.json()

        data_stuff = cls._traverse(resp.json(), path)

        return cls._build_df(data_stuff, kind, col_names)

    @classmethod
    def _traverse(cls, resp_json, path):
        x = resp_json
        for p in path:
            x = x[p]
        return x

    @classmethod
    def _build_df(cls, data_stuff, kind, col_names):
        df_dict = dict()
        if kind == 'value':
            for key in col_names:
                df_dict[key] = [x.get(key) for x in data_stuff]
        elif kind == 'subsequent data elements':
            for i, cn in enumerate(col_names):
                df_dict[cn] = [x[i] for x in data_stuff[1:]]
        elif kind == 'separate list':
            for i, cn in enumerate(col_names):
                df_dict[cn] = [x[i] for x in data_stuff[1:]]
        else:
            raise Exception(f"Unknown data kind: {kind}.")

        return pd.DataFrame(df_dict)
