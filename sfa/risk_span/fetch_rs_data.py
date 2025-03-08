import requests
from icecream import ic
import sfa.risk_span.gross_issuance.query as giq
import sfa.risk_span.servicer_perf.query as spq

GROSS_ISSUANCE_URL = "https://edgeapi.riskspan.com/RSEdgeRest/Edge/EdgeService?&auth_key=IMfDLgPp1y0TmmHkj4Hd3oXjYqdXP/vH4yRz6fQvAi8=&deal_name=_FNMA~_FHLMC~_GNMA1~_GNMA2&trade_date=19000101&bucket_file=%3CNewBucketingFile%3E%3CDataset%20Value=%22_FNMA~_FHLMC~_GNMA1~_GNMA2%22%20AgencyNameBucket=%221%22%20/%3E%3CBucket%20Type=%22FactorDate%22%20Value=%2260%22%20Step=%221%22%20/%3E%3CBucket%20Type=%22PoolAge%22%20Min=%221.0%22%20Max=%221.0%22/%3E%3CBucket%20Type=%22Coupon%22%20Min=%221.0%22%20Max=%229.0%22%20Step=%220.5%22%20/%3E%3C/NewBucketingFile%3E&row_limit=0"
SERVICER_PERFORMANCE_URL = "https://edgeapi.riskspan.com/RSEdgeRest/Edge/EdgeService?&auth_key=IMfDLgPp1y0TmmHkj4Hd3oXjYqdXP/vH4yRz6fQvAi8=&deal_name=_FNLOAN~_FHLOAN&trade_date=19000101&bucket_file=%3CNewBucketingFile%3E%3CDataset%20Value=%22_FNLOAN~_FHLOAN%22%20AgencyNameBucket=%221%22%20/%3E%3CBucket%20Type=%22FactorDate%22%20Value=%2224%22%20Step=%221%22%20/%3E%3CBucket%20Type=%22Servicer%22%20Value=%22Top10_Agency%22%20FilterFlag=%220%22%20Complement=%221%22%20/%3E%3CBucket%20Type=%22Coupon%22%20Min=%221.0%22%20Max=%229.0%22%20Step=%220.5%22%20/%3E%3C/NewBucketingFile%3E&row_limit=0"

COLLATERAL_RESULTS = 'CollateralResults'
LOAN_BUCKETING = 'LoanBucketing'
LOAN_BUCKET = 'LoanBucket'


def fetch_json(url):
  res = requests.get(url)
  return res.json()


def update_gross_issuance():
  gi_data = fetch_json(GROSS_ISSUANCE_URL)
  gi_loans = gi_data[COLLATERAL_RESULTS][LOAN_BUCKETING][LOAN_BUCKET]
  giq.delete_many({})
  for record in gi_loans:
    giq.add(record)


def update_servicer_perf():
  sp_data = fetch_json(SERVICER_PERFORMANCE_URL)
  sp_loans = sp_data[COLLATERAL_RESULTS][LOAN_BUCKETING][LOAN_BUCKET]
  spq.delete_many({})
  for record in sp_loans:
    spq.add(record)


update_gross_issuance()
update_servicer_perf()

# ic(fetch_json(GROSS_ISSUANCE_URL)['CollateralResults']['LoanBucketing']['LoanBucket'][0])