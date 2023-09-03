#!/bin/bash

IMP=mongoimport
MONGO_USER='test'
DB='hmdaDB'
LOCAL=true

declare -a STATES=$(cat state_codes.txt)
declare -a YEARS=(2018 2019 2020 2021 2022)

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
			STATES=($OPTARG)
			;;
		y)
			YEARS=($OPTARG)
			;;
	esac
done

for state in ${STATES[@]}; do
    echo "========================"
    echo "Loading $state"
    echo "========================"
	for year in ${YEARS[@]}; do
        echo "************************"
        echo "Loading $state: $year"
        echo "************************"
		if [ $LOCAL = true ] ; then
			$IMP --db $DB --collection ${state} --type "csv" --headerline --mode upsert --file ../raw_data/${state}_$year.csv
		else
			$IMP $CONNECT_STR --username $MONGO_USER --password $MONGO_PASSWD --db $DB --collection ${state} --type "csv" --headerline --mode upsert --file ../raw_data/${state}_$year.csv
		fi
	done
done
