"""
Generates a TSV file containing a summary of the
APIs in our database. Writes to stdout.
"""
import data.apis as apis
import data.cats as cats 

SEP = "\t"
ROW_END = '\n'


def _get_subsets(subsets: dict) -> str:
    """
    Prepares the API's subsets for the TSV format.
    """
    mbr_subsets = []
    for nm in subsets:
        if subsets[nm] == apis.IS_SUBSET_MBR:
             mbr_subsets.append(nm)   
    return ','.join(mbr_subsets)


def _ret_as_is(entry: str) -> str:
    """
    Returns the argument - must be a str.
    """
    assert isinstance(entry, str)
    return entry


API_FLDS = {
    apis.API_ID: _ret_as_is,
    apis.API_NM: _ret_as_is,
    cats.CAT_CODE: _ret_as_is,
    apis.SUBSET: _get_subsets,
}



def _as_tsv_row(*args):
    """
    Converts arguments to TSV row.
    """
    return SEP.join(args) + ROW_END


def _convert_api(api: dict) -> str:
    """
    Converts API to TSV row.
    """
    return _as_tsv_row(
        *[API_FLDS[fld](api[fld]) for fld in API_FLDS]
    )


def _produce_tsv(api_list: list):
    """
    Converts the APIs in the DB to a TSV-formatted string.
    """
    res = _as_tsv_row(*API_FLDS)
    for api in api_list:
        res += _convert_api(api)
    return res


def _get_apis():
    return apis.fetch_APIs()


def main():
    """
    Writes a TSV-formatted summary of our APIs to stdout.
    """
    api_list = _get_apis()
    print(_produce_tsv(api_list))
    

if __name__ == '__main__':
    main()
