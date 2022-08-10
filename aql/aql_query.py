
"""
Holds AQL classes related to the query section.
"""

import report.data_set as ds

import aql.aql_entities as aent
import aql.col_transforms as ctrn

ID = 'id'
QUERY = 'query'
QUERIES = 'queries'
QUERY_SPEC_ORDER = [ID, aent.INDEX, aent.ROWS, aent.COLS]


class SourceID(aent.AQLField):
    """
    Holds the ID of the API to call.
    """
    def __init__(self, src_id):
        super().__init__(ID, src_id)

    def exec(self, **kwargs) -> ds.DataSet:
        """
        Calls API and returns DataSet.
        """
        dset = None
        try:
            dset = ds.dset_from_raw_data(self.value)
        except Exception:
            pass
        if not dset:
            # If we could not construct a DataSet from an API call,
            # we immediately stop exec'ing our AQL program.
            # TODO: we should add the data source's name to this message.
            raise NotImplementedError(
                "A data source you called is currently unavailable. "
                "Our team has been notified and is looking into this."
            )
        return dset


class AQLQuery(aent.PipelineAQLDict):
    """
    Holds query to fetch and transform a DataSet from a single source.
    """
    def __init__(self, components, order=QUERY_SPEC_ORDER):
        aent._validate_comps(QUERY, components, QUERY_SPEC_ORDER, mandatory=ID)
        super().__init__(QUERY, components, order)
        if aent.COLS not in self.components:
            self.components[aent.COLS] = ctrn.DefaultColSpecs()
            self.order.append(aent.COLS)

    def exec(self, **kwargs) -> ds.DataSet:
        ret = kwargs.copy()
        for k in self.order:
            ret[aent.DS] = self.components[k].exec(**ret)
        return ret[aent.DS]


def create_query_from_id(src_id: str) -> AQLQuery:
    comps = {ID: SourceID(src_id)}
    return AQLQuery(comps)


class AQLQueries(aent.AQLList):
    """
    List of AQL queries.
    """
    def __init__(self, queries):
        for query in queries:
            if not isinstance(query, AQLQuery):
                raise TypeError(f'Bad query in AQLQueries: {type(query)=}')
        super().__init__(QUERIES, queries)

    def exec(self, **kwargs):
        """
        Sequentially executes each element of the list. The return from the
        execution of a prior element may be used in the execution of the
        next.
        """
        kwargs[aent.DSS] = []
        for comp in self.components:
            kwargs[aent.DSS].append(comp.exec(**kwargs))
        return kwargs


def create_empty_queries():
    return AQLQueries([])
