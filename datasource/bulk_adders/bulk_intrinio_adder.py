
"""
This is a rough first cut with data hard-coded.
We will refine this as it proves useful.
"""
import os

import datasource.ds_adder as dadd
import datasource.sources.intrinio_source as isrc

AUTH_KEY = dadd.AUTH_KEY

source = dadd.INTRIN

dow_stocks = {
    # 'AXP': 'American Express',
    'AMGN': 'Amgen',
    # 'AAPL': 'Apple',
    'BA': 'Boeing',
    # 'CAT': 'Caterpillar',
    'CSCO': 'Cisco Systems',
    'CVX': 'Chevron',
    # 'GS': 'Goldman Sachs',
    # 'HD': 'Home Depot',
    'HON': 'Honeywell International',
    # 'IBM': 'International Business Machines',
    'INTC': 'Intel',
    'JNJ': 'Johnson & Johnson',
    'KO': 'Coca-Cola',
    'JPM': 'JPMorgan Chase',
    'MCD': 'McDonald’s',
    # 'MMM': '3M',
    # 'MRK': 'Merck',
    'MSFT': 'Microsoft',
    'NKE': 'Nike',
    'PG': 'Procter & Gamble',
    'TRV': 'Travelers Companies',
    'UNH': 'UnitedHealth Group',
    'CRM': 'Salesforce',
    'VZ': 'Verizon Communications',
    'V': 'Visa',
    'WBA': 'Walgreens Boots Alliance',
    'WMT': 'Walmart',
    'DIS': 'Walt Disney',
}

ds_info = {
    AUTH_KEY: os.environ['DS_ADDER_KEY'],
    'creator': source,
    'name': isrc.CLOSE_PRICE_TEXT,
    'descr': 'Market close stock price for the last several years.',
    'cite': 'Intrinio API',
    'cat_code': 'EQUIT',
    'stype': '1D',
    'domain': 'default',
}


def main():
    stocks = dow_stocks
    for ticker in stocks:
        this_ds = ds_info.copy()
        this_ds[isrc.TICKER] = ticker
        this_ds[isrc.COMPANY_NAME] = stocks[ticker]
        this_ds['name'] = f'{stocks[ticker]}{ds_info["name"]}'
        dsrc = dadd.from_dict(source, this_ds)
        print(dsrc)
        auth_key = this_ds[AUTH_KEY]
        del this_ds[AUTH_KEY]
        ret = dsrc.to_db(pass_phrase=auth_key)
        print(f'{ret=}')
        if ret != 0:
            print(f"Stopping due to error adding: {this_ds['name']=}")
            exit(1)


if __name__ == "__main__":
    main()
