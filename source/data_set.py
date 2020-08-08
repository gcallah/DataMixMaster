import json


class DataSet(object):

    def __init__(self, api, resp):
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
            dsub=self.stype,

            api_resp_hdrs=self.api_resp_hdrs,
            our_hdrs=self.our_hdrs,

            col_names=self.col_names,
            data=self.data
        )
