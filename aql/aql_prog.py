

import report.data_set as ds
import aql.aql_entities as aent
import aql.aql_post_join as apj
import aql.aql_query as aqry
import aql.before_queries as bqry

DS = aent.DS
DSS = aent.DSS
DataSet = ds.DataSet

AQLObject = aent.AQLObject

JOIN = 'join'
ROW_JOINS = 'row-joins'

JOIN_ORDER = [ROW_JOINS]

BEFORE_QUERIES = bqry.BEFORE_QUERIES
QUERIES = aqry.QUERIES
POST_JOIN = apj.POST_JOIN
PROG_EXEC_ORDER = [BEFORE_QUERIES, QUERIES, JOIN, POST_JOIN]

AQL_PROG_NM = 'AQL Program'


class ProgJoin(aent.PipelineAQLDict):
    """
    Holds program-level join instructions.
    """
    def __init__(self, name, components, order=JOIN_ORDER):
        super().__init__(name, components, order)

    def exec(self, **kwargs):
        print("Exec'ing ProgJoin")
        for join in self.order:
            kwargs[DSS] = self.components[join].exec(**kwargs)
        if DSS in kwargs:
            kwargs[DS] = ds.join_cols(kwargs[DSS])
        else:
            kwargs[DS] = ds.EMPTY_DATA_SET
        return kwargs


class AQLProg(aent.PipelineAQLDict):
    """
    Root of program tree.
    """
    def __init__(self, components, order=PROG_EXEC_ORDER):
        """
        We insert a default JOIN if the user does not supply one.
        """
        if JOIN not in components:
            components[JOIN] = ProgJoin(JOIN, {})
        super().__init__(AQL_PROG_NM, components, order)

    def exec(self) -> ds.DataSet:
        result = dict()
        for comp in self.order:
            print(f'Execing {comp=}')
            ret = self.components[comp].exec(**result)
            result.update(ret)
        return result.get(DS)
