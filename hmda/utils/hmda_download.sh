# We should just download a list of states to this dir.
declare -a STATES=$(cat state_codes.txt)
YEARS=(2018 2019 2020 2021)

while getopts 'xs:y:' OPTION; do
	case "$OPTION" in
		x)
			LOCAL=false
			CONNECT_STR="mongodb+srv://koukoumongo1.yud9b.mongodb.net/$DB"
		       	MONGO_USER="gcallah"
			PASSWORD="$MONGO_PASSWD"
			;;
		s)
			declare -a STATES=$OPTARG
			;;
		y)
			declare -a YEARS=$OPTARG
			;;
	esac
done

for state in ${STATES[@]}; do
	for year in ${YEARS[@]}; do
		curl "https://ffiec.cfpb.gov/v2/data-browser-api/view/csv?states=$state&years=$year" | grep -o '"[^"]*"' | xargs curl > ../raw_data/${state}_$year.csv
	done
done
