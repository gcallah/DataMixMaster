#!/bin/bash

IMP=mongoimport
EXP=mongoexport
MONGO_USER='test'
DB='hmdaDB'

declare -a STATES=$(cat state_codes.txt)

for state in ${STATES[@]}; do
	$EXP --db $DB --collection ${state} --out=${state}.csv

	CONNECT_STR="mongodb+srv://koukoumongo1.yud9b.mongodb.net/$DB"
	MONGO_USER="gcallah"
	PASSWORD="$MONGO_PASSWD"
	$IMP $CONNECT_STR --username $MONGO_USER --password $MONGO_PASSWD --db $DB --collection ${state} --type "json" --drop --file ${state}.csv
done
