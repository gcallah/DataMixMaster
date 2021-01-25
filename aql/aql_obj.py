# Copyright © 2021 API MixMaster LLC. All rights reserved.
from typing import List, Callable

from source.data_set import DataSet
from source.join_cols import join_cols
from source.transform import select, type_ds, rename, update_freq
from apimm_utils.func import compose


NO_CHANGE = None


class AQLObj:
    """
    Base class for all executable AQL statements.
    """

    def __init__(self):
        pass

    def exec(self):
        raise NotImplementedError()


class TargetStmt:
    """
    Target Statement

    Describes character of result DataSet: its frequency, origin, etc.
    """

    def __init__(self, freq=None):
        super().__init__()
        self.freq = freq

    def __str__(self):
        return str({'freq': self.freq})

    def __eq__(self, other):
        if type(self) != type(other):
            return False

        return self.freq == other.freq


class TIStmt(AQLObj):
    """
    Transformation Instruction Statement
    """

    def __init__(self,
                 names,
                 type_: str = None,
                 func: str = None,
                 rename_: dict = None,
                 target: TargetStmt = None):
        super().__init__()
        self.names = names
        self.type_ = type_
        self.func = func
        self.rename = rename_
        self.target = target

    def __eq__(self, other):
        if type(self) != type(other):
            return False

        return all([self.names == other.names,
                    self.type_ == other.type_,
                    self.func == other.func,
                    self.rename == other.rename,
                    self.target == other.target])

    def exec(self) -> Callable[[DataSet], DataSet]:
        return compose(
            [select(self.names),
             type_ds(self.type_),
             update_freq(self.target.freq, self.func),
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

    def __init__(self,
                 sources: List[APIStmt],
                 join: JoinStmt):
        super().__init__()
        self.sources = sources
        self.join = join

    def __eq__(self, other):
        if type(other) != type(self):
            return False

        return self.join == other.join and self.sources == other.sources

    def exec(self) -> DataSet:
        dss = [s.exec() for s in self.sources]
        return self.join.exec()(dss)
