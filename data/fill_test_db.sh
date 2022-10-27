#!/bin/sh

# Fills cloud test DB with prod data.

DB='test_apiDB'
CONNECT_STR="mongodb+srv://koukoumongo1.yud9b.mongodb.net/$DB"
USER=gcallah

BKUP_DIR=bkup
IMP=/usr/local/bin/mongoimport

# Fill the cloud test database:
$IMP --db $DB --collection categories --drop --file $BKUP_DIR/categories.json $CONNECT_STR --username $USER --password $MONGO_PASSWD
$IMP --db $DB --collection APIs --drop --file $BKUP_DIR/APIs.json $CONNECT_STR --username $USER --password $MONGO_PASSWD
