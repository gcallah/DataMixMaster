#!/bin/sh

CONNECT_STR="mongodb+srv://koukoumongo1.yud9b.mongodb.net/apiDB"
USER=gcallah
BKUP_DIR=bkup
EXP=/usr/local/bin/mongoexport

$EXP --collection=categories --db=apiDB --out=$BKUP_DIR/categories.json $CONNECT_STR --username $USER --password $MONGO_PASSWD
$EXP --collection=APIs --db=apiDB --out=$BKUP_DIR/APIs.json $CONNECT_STR --username $USER --password $MONGO_PASSWD
git commit $BKUP_DIR/*.json -m "Mongo DB backup"
git pull origin staging
git push origin staging
