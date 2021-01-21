# Copyright © 2021 API MixMaster LLC. All rights reserved.
from source.data_set import DataSet


class AQLObj:
    """
    Base class for all executable AQL statements.
    """

    def __init__(self):
        pass

    def exec(self):
        raise NotImplementedError()


class APIStmt(AQLObj):
    """
    Represents an API statement.
    """

    def __init__(self, api_id):
        super().__init__()
        self.api_id = api_id

    def exec(self) -> DataSet:
        return DataSet.from_api_call(self.api_id)
