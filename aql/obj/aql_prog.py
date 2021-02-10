#!/usr/bin/env python3

# Copyright © 2021 API MixMaster LLC. All rights reserved.

import sys
from typing import List

from aql.obj.join_queries import AQLJoin
from aql.obj.common import DSS
from aql.obj.base import OrderedAQLDict
from source.data_set import DataSet


"""
File contains full AQL Program.
"""


class AQLProg(OrderedAQLDict):
    """
    Root of program tree.
    """
    def __init__(self, name, dct, order):
        from aql.parse import JOIN_QUERIES
        if JOIN_QUERIES not in dct:
            from aql.parse import DEF_JOIN_QUERIES_ORD
            dct[JOIN_QUERIES] = AQLJoin(JOIN_QUERIES,
                                        dct=dict(),
                                        order=DEF_JOIN_QUERIES_ORD)
        super().__init__(name, dct, order)

    def exec(self) -> DataSet:
        kwargs = self.before_queries()
        kwargs[DSS] = self.queries(**kwargs)
        ds = self.join(**kwargs)
        ds = self.post_join(ds)
        return ds

    def before_queries(self) -> dict:
        from aql.parse import BEFORE_QUERIES
        target = self.dct.get(BEFORE_QUERIES)
        return target.exec() if target else dict()

    def queries(self, **kwargs) -> List[DataSet]:
        from aql.parse import QUERIES
        queries = self.dct.get(QUERIES)
        return queries.exec(**kwargs) if queries else list()

    def join(self, **kwargs) -> DataSet:
        from aql.parse import JOIN_QUERIES
        join = self.dct.get(JOIN_QUERIES)
        return join.exec(**kwargs)

    def post_join(self, ds):
        from aql.parse import POST_JOIN
        post_join = self.dct.get(POST_JOIN)
        if post_join:
            ds = post_join.exec(ds)
        return ds


def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} [yaml_file]")
        return
    yaml_file = open(sys.argv[1], "r")
    yaml_text = yaml_file.read()
    from aql.parse import parse_aql
    aql = parse_aql(yaml_text)
    aql.pretty_print()
    ds = aql.exec()
    print(ds)


if __name__ == "__main__":
    main()
