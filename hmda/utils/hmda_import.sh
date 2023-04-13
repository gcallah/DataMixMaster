IMP=/usr/bin/mongoimport
DB="test_hmda"

declare -a STATES=$(sed 's/.[^A-Z]//' fips_codes.py)
YEAR=2021

for state in ${STATES[@]}; do
	$IMP --db $DB --collection ${state} --type "csv" --headerline --file ../raw_data/${state}_$YEAR.csv
done
