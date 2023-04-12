declare -a STATES=$(sed 's/.[^A-Z]//' fips_codes.py)
YEAR=2018

for state in ${STATES[@]}; do
	# touch raw_data/${state}_${YEAR}.csv
	curl "https://ffiec.cfpb.gov/v2/data-browser-api/view/csv?states=$state&years=$YEAR" | grep -o '"[^"]*"' | xargs curl > ../raw_data/${state}_$YEAR.csv
done
