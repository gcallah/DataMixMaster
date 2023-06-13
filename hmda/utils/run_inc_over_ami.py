import hmda.utils.hmda_verif as verif
import hmda.utils.fix_int_codes as fix_int


def main():

    states = input("What state(s) would you like to run? Enter a comma"
                   " seperated list of state codes, or leave empty for every"
                   " state: \n")
    years = input("What year(s) would you like to run? Enter a comma"
                  " seperated list of years, or leave empty for every"
                  " year (2018-2021): \n")

    if (states == ''):
        states = []
        with open('state_codes.txt') as file:
            for line in file:
                states.append(line.rstrip())
    else:
        states = states.split(',')

    if (years == ''):
        years = [2018, 2019, 2020, 2021]
    else:
        years = years.split(',')

    for state in states:
        for year in years:
            if (verif.codes_are_correct(state, year)):
                if (verif.inc_div_ami_calcd(state, year)):
                    print('Moving to next...')
                else:
                    print('Calculating inc_div_ami')
                    print('pretend stuff is happening here!')
            else:
                print('Codes are incorrect! Trying to fix')
                fix_int.fix_ints(states=[state], years=[year])


if __name__ == '__main__':
    main()
