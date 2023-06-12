#!/bin/bash

IMP=mongoimport
EXP=mongoexport
MONGO_USER='test'
DB='hmdaDB'

# $EXP --db $DB --collection "AL" --out="AL.csv"


CONNECT_STR="mongodb+srv://koukoumongo1.yud9b.mongodb.net/$DB"
MONGO_USER="gcallah"
PASSWORD="$MONGO_PASSWD"
$IMP $CONNECT_STR --username $MONGO_USER --password $MONGO_PASSWD --db $DB --collection "CA" --type "json" --drop --file "CA.csv"
# $IMP --db $DB --collection "WV" --type "json" --file "test.csv"
