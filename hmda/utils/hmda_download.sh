# We should just download a list of states to this dir.
declare -a STATES='AL'
# declare -a STATES=$(cat state_codes.txt)
YEAR=2021

for state in ${STATES[@]}; do
	curl "https://ffiec.cfpb.gov/v2/data-browser-api/view/csv?states=$state&years=$YEAR" | grep -o '"[^"]*"' | xargs curl > ../raw_data/${state}_$YEAR.csv
done
