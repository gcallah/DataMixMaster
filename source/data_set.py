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

            self.col_names = None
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
