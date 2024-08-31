"""
This is our class that describes Statistics Canada data sources.
"""
from copy import deepcopy

import re

import backendcore.data.form_filler as ff

from common.api_consts import (
    API_ID, API_SUBSET, BY_COL_NM, CREATOR,
    CITE, COL_HDR_PATH,
    DATA_PATH, DOMAIN, KEY_TYPE,
    PK_NM, URL, PATHING_LEGACY, STRUCT,
    DATA_COL_LEGACY, DATA_COL,
    POS_TYPE, DICT_TYPE, POS, VAL, KEY,
    ALL, POS_SINGLE, ANY, DICT, LIST, LEGACY,
    PROVINCE,
)
import datasource.data_source as dsrc
import datasource.sources.json_source as jsrc
from datasource.url_loader import (METHOD, POST, JSON)
import geo_data.can_prov_query as cpq

# A bunch o' constants for STATCAN:
STATCAN = 'STATCAN'
LATESTN = 'latestN'
OBJ = 'object'
VEC_DATA = 'vectorDataPoint'
STATCAN_DATA_PATH = [
    {STRUCT: LIST, POS_TYPE: POS_SINGLE, POS: 0},
    {STRUCT: DICT, DICT_TYPE: VAL, POS_TYPE: POS_SINGLE, POS: OBJ},
    {STRUCT: DICT, DICT_TYPE: VAL, POS_TYPE: POS_SINGLE, POS: VEC_DATA},
    {STRUCT: LIST, POS_TYPE: ALL},
    {STRUCT: DICT, DICT_TYPE: VAL, POS_TYPE: ALL}
  ]
STATCAN_COL_HDR_PATH = [
    {STRUCT: LIST, POS_TYPE: POS_SINGLE, POS: 0},
    {STRUCT: DICT, DICT_TYPE: VAL, POS_TYPE: POS_SINGLE, POS: OBJ},
    {STRUCT: DICT, DICT_TYPE: VAL, POS_TYPE: POS_SINGLE, POS: VEC_DATA},
    {STRUCT: LIST, POS_TYPE: ANY},
    {STRUCT: DICT, DICT_TYPE: KEY, POS_TYPE: ALL}
  ]
STATCAN_DATA_COL = 'value'
STATCAN_URL = ("https://www150.statcan.gc.ca/t1/wds/rest/"
               "getDataFromVectorsAndLatestNPeriods")
STATCAN_LEGACY = {PATHING_LEGACY: False, DATA_COL_LEGACY: False}
VECTOR_ID = 'vectorId'

RECORD_LIMIT = 10000  # so we dunna try to fetch tae much data


class StatCanSource(jsrc.JsonSource):
    """
    Used for adding data sources from STATCAN
    """
    def _get_vector_id(self, flds):
        vec_val = flds.get(VECTOR_ID, None)
        if vec_val is None:
            raise KeyError("No vectorID")
        if isinstance(vec_val, str):
            vec_id = re.sub(r'^[Vv]', '', vec_val)
            if re.search(r'[A-Za-z]', vec_id):
                raise ValueError("Make sure the vectorID is in the correct"
                                 " format")
            return int(vec_id)
        else:
            return vec_val

    def get_flds_to_remove(self):
        # return [URL, LEGACY, COL_HDR_PATH, DATA_PATH]
        return []

    def _defaults(self, flds):
        super()._defaults(flds)
        self.flds[URL] = STATCAN_URL
        self.flds[LEGACY] = deepcopy(STATCAN_LEGACY)
        # COL_HDR_PATH is a list because some APIs require traversing levels:
        self.flds[COL_HDR_PATH] = deepcopy(STATCAN_COL_HDR_PATH)
        # DATA_PATH is a list because some APIs require traversing levels:
        self.flds[DATA_PATH] = deepcopy(STATCAN_DATA_PATH)
        self.flds[API_SUBSET] = dsrc.DEF_API_SUBSET
        # We used to use a pk_nm of refPerRaw, however it appears some statcan
        # sources don't have this value. Using refPer for now.
        self.flds[PK_NM] = 'refPer'
        self.flds[KEY_TYPE] = BY_COL_NM
        self.flds[METHOD] = POST
        self.flds[dsrc.COUNTRY] = 'CAN'

    def _init_cols(self, flds, **kwargs):
        self.flds[DATA_COL] = STATCAN_DATA_COL

    def _dsrc_specific(self, flds):
        # API specific fields:
        vec_id = self._get_vector_id(flds)
        self.flds[API_ID] = "STCN" + str(vec_id)
        self.flds[JSON] = [{VECTOR_ID: vec_id,
                            LATESTN: RECORD_LIMIT}]
        self.flds[VECTOR_ID] = vec_id

    def __init__(self, flds):
        """
        No series id will raise key error.
        """
        super().__init__(flds)


FAKE_VECTOR_ID = '124512'
BAD_STATCAN_JSON = {
    CREATOR: STATCAN,
    dsrc.NAME: 'A fine STATCAN name',
    dsrc.CAT_CODE: 'ANY_CODE',
    dsrc.STYPE: dsrc.DAILY,
    DOMAIN: 'total',
}
GOOD_STATCAN_JSON = BAD_STATCAN_JSON.copy()
# Add necessary field:
GOOD_STATCAN_JSON[VECTOR_ID] = FAKE_VECTOR_ID

VEC_HELP = ("To find the Vector ID, click Add/Remove data. In the pop-up that "
            "appears navigate to customize layout tab, and finally check "
            "'Display Vector identifier and coordinate' before clicking "
            "Apply. The Vector ID for each time series will now be displayed "
            "in the data set's row. It is in the format of a v followed by a "
            "string of numbers. IE: 'v52673496' or 'v121820'.")

STATCAN_FORM = (dsrc.DSRC_COMMON_FLDS
                +
                [
                 {
                     ff.FLD_NM: CREATOR,
                     ff.DEFAULT: STATCAN,
                 },
                 {
                     ff.FLD_NM: VECTOR_ID,
                     ff.FLD_LEN: 12,
                     ff.QSTN: "What is the vector ID?",
                     ff.HELPER: VEC_HELP,
                 },
                 {
                     ff.FLD_NM: CITE,
                     ff.FLD_LEN: dsrc.DESCR_LEN,
                     ff.QSTN: 'How should we cite this API',
                     ff.DEFAULT: 'Statistics Canada'
                 },
                 {
                     ff.FLD_NM: PROVINCE,
                     ff.QSTN: 'What province is this data from?',
                     ff.CHOICES: cpq.get_choices(),
                     ff.OPT: True,
                     ff.DEFAULT: ''
                 }
                ])


def get_form_flds():
    return STATCAN_FORM


def main():
    new_fsrc = StatCanSource(GOOD_STATCAN_JSON)
    print(new_fsrc)


if __name__ == "__main__":
    main()
