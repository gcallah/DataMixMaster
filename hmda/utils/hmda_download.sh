#!/bin/bash
declare -a STATES=$(cat state_codes.txt)
declare -a YEARS=(2018 2019 2020 2021 2022)

while getopts 'xs:y:' OPTION; do
	case "$OPTION" in
		s)
			STATES=($OPTARG)
			;;
		y)
			YEARS=($OPTARG)
			;;
	esac
done

for state in ${STATES[@]}; do
	for year in ${YEARS[@]}; do
		curl "https://ffiec.cfpb.gov/v2/data-browser-api/view/csv?states=$state&years=$year" | grep -o '"[^"]*"' | xargs curl > ../raw_data/${state}_$year.csv
	done
done
