#!/bin/sh

USER=gcallah
USER_CONNECT_STR="mongodb+srv://koukoumongo1.yud9b.mongodb.net/userDB"
API_CONNECT_STR="mongodb+srv://koukoumongo1.yud9b.mongodb.net/apiDB"
DATA_DIR=/Users/gcallah/Business/APIMixMaster/data
BKUP_DIR=$DATA_DIR/bkup
EXP=/usr/local/bin/mongoexport

$EXP --collection=users --db=userDB --out=$BKUP_DIR/users.json $USER_CONNECT_STR --username $USER --password $MONGO_PASSWD
$EXP --collection=categories --db=apiDB --out=$BKUP_DIR/categories.json $API_CONNECT_STR --username $USER --password $MONGO_PASSWD
$EXP --collection=APIs --db=apiDB --out=$BKUP_DIR/APIs.json $API_CONNECT_STR --username $USER --password $MONGO_PASSWD
$EXP --collection=countries --db=apiDB --out=$BKUP_DIR/countries.json $API_CONNECT_STR --username $USER --password $MONGO_PASSWD
$EXP --collection=states --db=apiDB --out=$BKUP_DIR/states.json $API_CONNECT_STR --username $USER --password $MONGO_PASSWD
cd $DATA_DIR; git commit $BKUP_DIR/*.json -m "Mongo DB backup"; git pull origin staging; git push origin staging
