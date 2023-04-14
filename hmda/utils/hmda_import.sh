IMP=mongoimport
MONGO_USER='gcallah'
DB="hmdaDB"

CONNECT_STR="mongodb+srv://koukoumongo1.yud9b.mongodb.net/hmdaDB"

if [ -z $MONGO_PASSWD ]
then
    echo "You must set MONGO_PASSWD in your env before running this script."
    exit 1
fi

# declare -a STATES=$(cat state_codes.txt)
declare -a STATES='AL'
YEAR=2021

for state in ${STATES[@]}; do
	$IMP $CONNECT_STR --username $MONGO_USER --password $MONGO_PASSWD --db $DB --collection ${state} --type "csv" --headerline --file ../raw_data/${state}_$YEAR.csv
done
