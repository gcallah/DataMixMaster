"""
Generates a CSV file containing a summary of the
APIs in our database. Writes to stdout.
"""
import typing as t

import api_data.api_query as aqry

sep = "\t"  # might want other seps down the road!
ROW_END = '\n'

KOUKOU_SS = 'KouKou'
AFRICA_SS = 'Africa'
SFA_SS = 'SFA'


CSV_FLDS = {
    aqry.API_ID: lambda api: api[aqry.API_ID],
    aqry.API_NM: lambda api: api[aqry.API_NM],
    aqry.CAT_CODE: lambda api: api.get(aqry.CAT_CODE, ''),
    KOUKOU_SS: lambda api: str(api.get(KOUKOU_SS, 0)),
    AFRICA_SS: lambda api: str(api.get(AFRICA_SS, 0)),
    SFA_SS: lambda api: str(api.get(SFA_SS, 0)),
}


def _as_csv_row(*args):
    """
    Converts arguments to CSV row.
    """
    return sep.join(args) + ROW_END


def _convert_api(api: dict) -> str:
    """
    Converts API to CSV row.
    """
    return _as_csv_row(
        *[CSV_FLDS[fld](api) for fld in CSV_FLDS]
    )


def produce_csv(api_list: list):
    """
    Converts the APIs in the DB to a CSV-formatted string.
    """
    res = _as_csv_row(*API_FLDS)
    for api in api_list:
        res += _convert_api(api)
    return res


API_FLDS = {
    aqry.API_ID: lambda api: api[aqry.API_ID],
    aqry.API_NM: lambda api: api[aqry.API_NM],
    aqry.CAT_CODE: lambda api: api.get(aqry.CAT_CODE, ''),
    aqry.STYPE: lambda api: api.get(aqry.STYPE, ''),
    KOUKOU_SS: lambda api: api[aqry.API_SUBSET].get(KOUKOU_SS, ''),
    AFRICA_SS: lambda api: api[aqry.API_SUBSET].get(AFRICA_SS, ''),
    SFA_SS: lambda api: api[aqry.API_SUBSET].get(SFA_SS, ''),
}


def _prep_apis(api_list: list) -> t.List[dict]:
    """
    Put APIs into a structure that will make it easy
    to assemble a CSV.
    """
    return [{
        fld: API_FLDS[fld](api) for fld in API_FLDS
    } for api in api_list]


def _get_apis():
    return aqry.fetch_APIs()


def get_summary():
    """
    Here we have a different entry point than main(), where
    this can be used as a module to fetch formatted, simplified
    APIs.
    """
    return _prep_apis(_get_apis())


def main():
    """
    Writes a CSV-formatted summary of our APIs to stdout.
    """
    print(produce_csv(get_summary()))
    return 0


if __name__ == '__main__':
    main()
