IMP=mongoimport
MONGO_USER='test'
DB='hmdaDB'
LOCAL=true

declare -a STATES=$(cat state_codes.txt)
YEAR=2021

CONNECT_STR="mongodb://localhost:27017"

if [ -z $MONGO_PASSWD ]
then
    echo "You must set MONGO_PASSWD in your env before running this script."
    exit 1
fi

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
			svalue="$OPTARG"
			;;
		y)
			YEAR="$OPTARG"
			;;
	esac
done

for state in ${STATES[@]}; do
	if [ $LOCAL = true ] ; then
		$IMP --db $DB --collection ${state} --type "csv" --headerline --file ../raw_data/${state}_$YEAR.csv
	else
		$IMP $CONNECT_STR --username $MONGO_USER --password $MONGO_PASSWD --db $DB --collection ${state} --type "csv" --headerline --file ../raw_data/${state}_$YEAR.csv
	fi
done
