"""
Generates a CSV file containing a summary of the
APIs in our database. Writes to stdout.
"""
import api_data.api_query as aqry

SEP = "\t"  # might want other seps down the road!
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
    return SEP.join(args) + ROW_END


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
    if api_list:
        for api in api_list:
            res += _convert_api(api)
    return res


API_FLDS = {
    aqry.API_ID: lambda api: api.get(aqry.API_ID),
    aqry.API_NM: lambda api: api.get(aqry.API_NM),
    aqry.CAT_CODE: lambda api: api.get(aqry.CAT_CODE, ''),
    aqry.STYPE: lambda api: api.get(aqry.STYPE, ''),
    KOUKOU_SS: lambda api: api.get(aqry.API_SUBSET, {}).get(KOUKOU_SS, ''),
    AFRICA_SS: lambda api: api.get(aqry.API_SUBSET, {}).get(AFRICA_SS, ''),
    SFA_SS: lambda api: api.get(aqry.API_SUBSET, {}).get(SFA_SS, ''),
}


def prep_apis(api_list: list) -> list:
    """
    Put APIs into a structure that will make it easy
    to assemble a CSV.
    """
    print(f'{api_list=}')
    if not api_list:
        return None
    return [{
        fld: API_FLDS[fld](api) for fld in API_FLDS
    } for api in api_list]


def get_apis():
    return aqry.fetch_list()


def get_summary():
    """
    Here we have a different entry point than main(), where
    this can be used as a module to fetch formatted, simplified
    APIs.
    """
    return prep_apis(get_apis())


def main():
    """
    Writes a CSV-formatted summary of our APIs to stdout.
    """
    print(produce_csv(get_summary()))
    return 0


if __name__ == '__main__':
    main()
