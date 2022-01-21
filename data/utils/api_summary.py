"""
Generates a TSV file containing a summary of the
APIs in our database. Writes to stdout.
"""
import typing as t

import data.apis as apis
import data.cats as cats 

SEP = "\t"
ROW_END = '\n'

KOUKOU_SS = 'KouKou'
AFRICA_SS = 'Africa'
SFA_SS = 'SFA'


TSV_FLDS = {
    apis.API_ID: lambda api: api[apis.API_ID],
    apis.API_NM: lambda api: api[apis.API_NM],
    cats.CAT_CODE: lambda api: api[cats.CAT_CODE],
    KOUKOU_SS: lambda api: str(api[KOUKOU_SS]),
    AFRICA_SS: lambda api: str(api[AFRICA_SS]),
    SFA_SS: lambda api: str(api[SFA_SS]),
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
        *[TSV_FLDS[fld](api) for fld in TSV_FLDS]
    )


def _produce_tsv(api_list: list):
    """
    Converts the APIs in the DB to a TSV-formatted string.
    """
    res = _as_tsv_row(*API_FLDS)
    for api in api_list:
        res += _convert_api(api)
    return res


API_FLDS = {
    apis.API_ID: lambda api: api[apis.API_ID],
    apis.API_NM: lambda api: api[apis.API_NM],
    cats.CAT_CODE: lambda api: api[cats.CAT_CODE],
    KOUKOU_SS: lambda api: api[apis.SUBSET][KOUKOU_SS],
    AFRICA_SS: lambda api: api[apis.SUBSET][AFRICA_SS],
    SFA_SS: lambda api: api[apis.SUBSET][SFA_SS],
}


def _prep_apis(api_list: list) -> t.List[dict]:
    """
    Put APIs into a structure that will make it easy
    to assemble a TSV.
    """
    return [{
        fld: API_FLDS[fld](api) for fld in API_FLDS
    } for api in api_list]


def _get_apis():
    return apis.fetch_APIs()


def main():
    """
    Writes a TSV-formatted summary of our APIs to stdout.
    """
    api_list = _get_apis()
    api_list = _prep_apis(api_list)
    print(_produce_tsv(api_list))
    

if __name__ == '__main__':
    main()
