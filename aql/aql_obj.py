# Copyright © 2021 API MixMaster LLC. All rights reserved.

from typing import List, Optional

import yaml

from source.data_set import DataSet, DEF_DS_NAME, DEF_DS_DESCR
from source.join_cols import join_cols
from source.transform import select, type_ds, rename, update_freq
from apimm_utils.func import compose


NO_CHANGE = None


class TargetSec:
    """
    Target Section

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

    def as_yaml(self):
        return {'target': self.freq}


class TransInstSec:
    """
    Transformation Instruction Section
    """

    def __init__(self,
                 names,
                 type_: str = None,
                 func: str = None,
                 rename_: dict = None):
        super().__init__()
        self.names = names
        self.type_ = type_
        self.func = func
        self.rename = rename_

    def __eq__(self, other):
        if type(self) != type(other):
            return False
        return all([self.names == other.names,
                    self.type_ == other.type_,
                    self.func == other.func,
                    self.rename == other.rename])

    def as_yaml(self):
        return {
            'names': self.names,
            'type': self.type_,
            'func': self.func,
            'rename': self.rename
        }

    def exec(self, ds: DataSet, target: TargetSec) -> DataSet:
        f = compose(
            [select(self.names),
             type_ds(self.type_),
             update_freq(target.freq, self.func),
             rename(self.rename)],
        )
        return f(ds)


class ColSec:
    """
    Col Section
    """

    def __init__(self, tis: List[TransInstSec] = None):
        super().__init__()
        self.tis = tis or []

    def __eq__(self, other):
        if type(other) != type(self):
            return False
        return self.tis == other.tis

    def as_yaml(self):
        return {'cols': [t.as_yaml() for t in self.tis]}

    def exec(self, ds: DataSet, target: TargetSec) -> DataSet:
        if not self.tis:
            return ds
        dss = [ti.exec(ds, target) for ti in self.tis]
        return join_cols(dss)


class APISec:
    """
    Represents an API section.

    Attributes
    ----------
    api_id : str
        id of API to call
    col_sec: ColSec
        column section
    """

    def __init__(self,
                 api_id: Optional[str] = None,
                 col_sec: Optional[ColSec] = None):
        super().__init__()
        self.api_id = api_id
        self.col_sec = col_sec

    def __eq__(self, other):
        if type(other) != type(self):
            return False
        if self.api_id != other.api_id:
            return False
        return self.col_sec == other.col_sec

    def __str__(self):
        """
        Returns query str.
        """
        return yaml.dump(self.as_yaml())

    def as_yaml(self):
        if self.col_sec:
            return {self.api_id: self.col_sec.as_yaml()}
        return {self.api_id: None}

    def exec(self, target: TargetSec) -> DataSet:
        # todo: case where no api_id or no col_spec
        ds = DataSet.from_api_call(self.api_id)
        return self.col_sec.exec(ds, target)


class JoinSec:
    """
    Join Section
    """

    def __init__(self):
        super().__init__()

    def __eq__(self, other):
        if type(other) != type(self):
            return False
        return True

    def exec(self, dss) -> DataSet:
        return join_cols(dss)


class AQLProg:
    """
    Full AQL Program.

    Attributes
    ----------
    target: TargetSec
    sources: List[APISec]
    join: JoinSec
    """

    def __init__(self,
                 target: TargetSec = None,
                 sources: Optional[List[APISec]] = None,
                 join: Optional[JoinSec] = None):
        super().__init__()
        self.target = target or TargetSec()
        self.sources = sources or []
        self.join = join

    def __eq__(self, other):
        if type(other) != type(self):
            return False
        ret = True
        ret = ret and self.join == other.join
        ret = ret and self.sources == other.sources
        ret = ret and self.target == other.target
        return ret

    def __str__(self):
        """
        Returns an AQL query.
        """
        return yaml.dump(self.to_dict())

    def to_dict(self) -> dict:
        """
        Returns a dictionary representation of the AQL program.
        """
        prog = dict()
        prog.update(self.target.as_yaml())
        srcs = dict()
        for s in self.sources:
            srcs.update(s.as_yaml())
        prog.update({'APIs': srcs})
        return prog

    def exec(self) -> DataSet:
        """
        Executes the AQL program.
        """
        if not self.sources:
            return DataSet(name=DEF_DS_NAME,
                           descr=DEF_DS_DESCR)
        dss = [s.exec(self.target) for s in self.sources]
        return self.join.exec(dss)
