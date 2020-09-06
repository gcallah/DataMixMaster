import json


class DataSet(object):
    """
    This class holds our representation of a data set,
    which *may* be from an api, or might be constructed
    by us.
    """

    def __init__(self, api=None, resp=None):
        """
        We might be collecting the class members in a different way.
        """
        if api is not None:
            self.name = api.get('name')
            self.descr = api.get('descr')

            self.dtype = api.get('dtype')
            self.stype = api.get('stype')

            self.our_hdrs = None
            self.api_resp_hdrs = None

            self.col_names = _get_col_names(api, resp)
            self.data = resp.json()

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
            data=self.data
        )


def _get_col_names(api, resp):
    path = api.get('col_hdr_path')
    kind = api.get('col_hdr_kind')
    if path is None or kind is None:
        return None

    col_data = _traverse(resp.json(), path)

    return _extract(col_data, kind)


def _traverse(resp_json, path):
    x = resp_json
    for p in path:
        x = x[p]
    return x


def _extract(col_data, kind):
    col_names = []
    if kind == 'separate list':
        for element in col_data:
            col_names.append(element)
    elif kind in ('key', 'first data element'):
        fst_entry = col_data[0]
        for key in fst_entry:
            col_names.append(key)
    else:
        raise Exception(f"Unknown column header kind: {kind}.")

    return col_names
