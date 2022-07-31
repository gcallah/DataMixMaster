
"""
Holds AQL classes related to the query section.
"""

import report.data_set as ds

import aql.aql_entities as aent
import aql.col_transforms as ctrn

ID = 'id'
QUERY = 'query'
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
        dset = ds.dset_from_raw_data(self.value)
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
    def __init__(self, name, components, order=QUERY_SPEC_ORDER):
        aent._validate_comps(name, components, QUERY_SPEC_ORDER, mandatory=ID)
        super().__init__(name, components, order)
        if aent.COLS not in self.components:
            self.components[aent.COLS] = ctrn.DefaultColSpecs()
            self.order.append(aent.COLS)

    def exec(self, **kwargs) -> ds.DataSet:
        ret = kwargs.copy()
        for k in self.order:
            ret[aent.DS] = self.components[k].exec(**ret)
        return ret[aent.DS]
