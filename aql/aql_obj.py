# Copyright © 2021 API MixMaster LLC. All rights reserved.
from source.data_set import DataSet
from source.join_cols import join_cols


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

    def __eq__(self, other):
        if type(other) != type(self):
            return False

        return self.api_id == other.api_id

    def exec(self) -> DataSet:
        return DataSet.from_api_call(self.api_id)


class JoinStmt(AQLObj):
    """
    Join Statement
    """

    def __init__(self, sources):
        super().__init__()
        self.sources = sources

    def __eq__(self, other):
        if type(other) != type(self):
            return False

        return self.sources == other.sources

    def exec(self):
        dss = [s.exec() for s in self.sources]
        return join_cols(dss)


class AQLProg(AQLObj):
    """
    Full AQL Program.
    """

    def __init__(self, join: JoinStmt):
        super().__init__()
        self.join = join

    def __eq__(self, other):
        if type(other) != type(self):
            return False

        return self.join == other.join

    def exec(self) -> DataSet:
        return self.join.exec()
