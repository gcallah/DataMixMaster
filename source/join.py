import pandas as pd

from source.data_set import DataSet, TYPE_TO_PRIMARY_KEY


class Join:
    """
    Join two datasets.
    """

    @classmethod
    def simple_join(cls, ds1: DataSet, ds2: DataSet) -> DataSet:
        """
        Joins two datasets of like dtype and stype.
        """
        cls._validate(ds1, ds2)

        join_key = TYPE_TO_PRIMARY_KEY[(ds1.dtype, ds1.stype[1])]
        merged_df = pd.merge(ds1.data, ds2.data, how='outer', on=join_key)

        ds = DataSet.from_join(name=ds1.name + " + " + ds2.name,
                               descr=ds1.descr + " + " + ds2.descr,
                               dtype=ds1.dtype,
                               stype=ds1.stype,
                               df=merged_df)

        return ds

    @classmethod
    def _validate(cls, ds1, ds2):
        if ds1.dtype != ds2.dtype:
            raise Exception("The data sets' dtypes do not match.")
        if ds1.stype != ds2.stype:
            raise Exception("The data sets' stypes do not match.")
