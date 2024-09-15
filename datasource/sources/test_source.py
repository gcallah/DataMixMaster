import data.freq as frq

DATE = 'date'
VAL = 'value'

MONTHLY_DATA = [
    {DATE: '2020-01-01', VAL: 100},
    {DATE: '2020-02-01', VAL: 110},
    {DATE: '2020-03-01', VAL: 120},
    {DATE: '2020-04-01', VAL: 130},
    {DATE: '2020-05-01', VAL: 140},
    {DATE: '2020-06-01', VAL: 150},
    {DATE: '2020-07-01', VAL: 160},
    {DATE: '2020-08-01', VAL: 170},
    {DATE: '2020-09-01', VAL: 180},
    {DATE: '2020-10-01', VAL: 190},
    {DATE: '2020-11-01', VAL: 200},
    {DATE: '2020-12-01', VAL: 210},
    {DATE: '2021-01-01', VAL: 220},
    {DATE: '2021-02-01', VAL: 230},
    {DATE: '2021-03-01', VAL: 240},
    {DATE: '2021-04-01', VAL: 250},
    {DATE: '2021-05-01', VAL: 260},
    {DATE: '2021-06-01', VAL: 270},
    {DATE: '2021-07-01', VAL: 280},
    {DATE: '2021-08-01', VAL: 290},
    {DATE: '2021-09-01', VAL: 300},
    {DATE: '2021-10-01', VAL: 310},
    {DATE: '2021-11-01', VAL: 320},
    {DATE: '2021-12-01', VAL: 330},
]

QUARTERLY_DATA = [
    {DATE: '2020-01-01', VAL: 100},
    {DATE: '2020-04-01', VAL: 130},
    {DATE: '2020-07-01', VAL: 160},
    {DATE: '2020-10-01', VAL: 190},
    {DATE: '2021-01-01', VAL: 220},
    {DATE: '2021-04-01', VAL: 250},
    {DATE: '2021-07-01', VAL: 280},
    {DATE: '2021-10-01', VAL: 310},
]

ANNUAL_DATA = [
    {DATE: '2020-01-01', VAL: 100},
    {DATE: '2021-01-01', VAL: 220},
]


def get_data(freq: str = frq.ALT_MONTHLY):
    return MONTHLY_DATA
#     match freq:
#         case frq.ALT_MONTHLY:
#             return MONTHLY_DATA
#         case frq.ALT_ANNUALLY:
#             return ANNUAL_DATA
#         case frq.QUARTERLY:
#             return QUARTERLY_DATA


def main():
    print(get_data())


if __name__ == '__main__':
    main()
