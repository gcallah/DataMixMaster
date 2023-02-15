#!/bin/bash

USER=gcallah
USER_CONNECT_STR="mongodb+srv://koukoumongo1.yud9b.mongodb.net/userDB"
API_CONNECT_STR="mongodb+srv://koukoumongo1.yud9b.mongodb.net/apiDB"
TIME_SERIES_CONNECT_STR="mongodb+srv://koukoumongo1.yud9b.mongodb.net/time_seriesDB"
if [ -z $DATA_DIR ]
then
    DATA_DIR=/Users/gcallah/Business/APIMixMaster/data
fi
BKUP_DIR=$DATA_DIR/bkup
EXP=/usr/local/bin/mongoexport

if [ -z $MONGO_PASSWD ]
then
    echo "You must set MONGO_PASSWD in your env before running this script."
    exit 1
fi

declare -a APICollections=("categories" "APIs" "countries" "states" "api_stats" "queries" "reports" "report_destinations")
declare -a UserCollections=("auth_keys" "users")
declare -a TimeSeriesCollections=("time_series")

for collection in ${APICollections[@]}; do
    echo "Backing up $collection"
    $EXP --collection=$collection --db=apiDB --out=$BKUP_DIR/$collection.json $API_CONNECT_STR --username $USER --password $MONGO_PASSWD
done

for collection in ${UserCollections[@]}; do
    echo "Backing up $collection"
    $EXP --collection=$collection --db=userDB --out=$BKUP_DIR/$collection.json $USER_CONNECT_STR --username $USER --password $MONGO_PASSWD
done

for collection in ${TimeSeriesCollections[@]}; do
    echo "Backing up $collection"
    $EXP --collection=$collection --db=time_seriesDB --out=$BKUP_DIR/$collection.json $TIME_SERIES_CONNECT_STR --username $USER --password $MONGO_PASSWD
done

cd $DATA_DIR; git commit $BKUP_DIR/*.json -m "Mongo DB backup"; git pull origin master; git push origin master
