# Copyright © 2021 API MixMaster LLC. All rights reserved.
from typing import List, Callable
import pandas as pd

from source.data_set import DataSet
from source.join_cols import join_cols
from source.transform import select, type_, rename
from utils.func import compose


class AQLObj:
    """
    Base class for all executable AQL statements.
    """

    def __init__(self):
        pass

    def exec(self):
        raise NotImplementedError()


class TIStmt(AQLObj):
    """
    Transformation Instruction Statement
    """

    def __init__(self,
                 names,
                 typ: str = None,
                 rename: dict = None):
        super().__init__()
        self.names = names
        self.type_ = typ
        self.rename = rename

    def __eq__(self, other):
        return self.names == other.names

    def exec(self) -> Callable[[DataSet], DataSet]:
        return compose(
            [select(self.names),
             type_(self.type_),
             rename(self.rename)],
        )


class APIStmt(AQLObj):
    """
    Represents an API statement.

    Attributes
    ----------
    api_id : str
        id of API to call
    tis : List[TIStmt]
        transformation instructions
    """

    def __init__(self, api_id: str, tis: List[TIStmt] = None):
        super().__init__()
        self.api_id = api_id
        self.tis = tis or []

    def __eq__(self, other):
        if type(other) != type(self):
            return False

        if self.api_id != other.api_id:
            return False

        return self.tis == other.tis

    def exec(self) -> DataSet:
        ds = DataSet.from_api_call(self.api_id)
        if not self.tis:
            return ds

        fs = [ti.exec() for ti in self.tis]
        return join_cols([f(ds) for f in fs])


class JoinStmt(AQLObj):
    """
    Join Statement
    """

    def __init__(self):
        super().__init__()

    def __eq__(self, other):
        if type(other) != type(self):
            return False

        return True

    def exec(self) -> Callable[[List[DataSet]], DataSet]:
        return join_cols


class AQLProg(AQLObj):
    """
    Full AQL Program.
    """

    def __init__(self, sources: List[APIStmt], join: JoinStmt):
        super().__init__()
        self.sources = sources
        self.join = join

    def __eq__(self, other):
        if type(other) != type(self):
            return False

        return self.join == other.join

    def exec(self) -> DataSet:
        dss = [s.exec() for s in self.sources]
        return self.join.exec()(dss)
