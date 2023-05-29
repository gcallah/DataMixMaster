#!/bin/sh

date

declare -a YEARS=(2018 2019 2020 2021)
# declare -a YEARS=(2019 2020 2021)

if [ -z $1 ]
then
    echo "Usage: calc_inc_over_ami.sh [state_code]"
    exit 1
fi

state=$1
# county=$2

for year in ${YEARS[@]}
do
    echo "Processing $year"
    python3 calc_inc_over_ami.py $state $year # $county
done

date
