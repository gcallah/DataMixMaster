"""
This is our class that describes Intrinio data sources.
"""
from copy import deepcopy

from common.api_consts import (
    API_SUBSET, CREATOR, CITE, COL_HDR_PATH, STRUCT, DICT, ANY, ALL,
    DATA_PATH, POS_TYPE, KEY, VAL, LEGACY, PATHING_LEGACY, DICT_TYPE, SOURCE,
)
import datasource.data_source as dsrc
import datasource.sources.json_source as jsrc


# A bunch o' constants for Intrinio:
DMM_CREATOR = 'DMMSource'
NY_FED = 'New York Federal Reserve Bank'
COMPANY_NAME = 'company_name'
DMM_HDR_PATH = [
      {
        STRUCT: DICT,
        DICT_TYPE: VAL,
        POS_TYPE: ANY,
      },
      {STRUCT: DICT, DICT_TYPE: KEY, POS_TYPE: ALL}
]
DMM_DATA_PATH = [
      {
        STRUCT: DICT,
        DICT_TYPE: VAL,
        POS_TYPE: ALL,
      },
      {STRUCT: DICT, DICT_TYPE: VAL, POS_TYPE: ALL}
]
DMM_LEGACY = {PATHING_LEGACY: False}


class DMMSource(jsrc.JsonSource):
    """
    Used for data sources from our own data.
    """

    def _defaults(self, flds):
        self.flds[API_SUBSET] = dsrc.DEF_API_SUBSET
        self.flds[CITE] = NY_FED
        self.flds[SOURCE] = NY_FED
        self.flds[CREATOR] = DMM_CREATOR
        # COL_HDR_PATH is a list because some APIs require traversing levels:
        self.flds[COL_HDR_PATH] = deepcopy(DMM_HDR_PATH)
        # DATA_PATH is a list because some APIs require traversing levels:
        self.flds[DATA_PATH] = deepcopy(DMM_DATA_PATH)
        self.flds[LEGACY] = deepcopy(DMM_LEGACY)

    def __init__(self, flds):
        """
        """
        super().__init__(flds)
