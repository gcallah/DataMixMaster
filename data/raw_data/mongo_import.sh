#!/bin/sh
IMP=/usr/local/bin/mongoimport
DB="time_seriesDB"
COLLECT="time_series"

if [ -z $MONGO_PASSWD ]
then
    echo "You must set MONGO_PASSWD in your env before running this script."
    exit 1
fi
if [ -z $1 ]
then
    echo "You must pass a file name to import."
    exit 1
fi

$IMP "mongodb+srv://koukoumongo1.yud9b.mongodb.net/$DB" --db $DB --username gcallah --password $MONGO_PASSWD --collection $COLLECT --file=$1
