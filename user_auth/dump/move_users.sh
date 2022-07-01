#!/bin/sh

# Fills cloud with prod user data.

DB='userDB'
CONNECT_STR="mongodb+srv://koukoumongo1.yud9b.mongodb.net/$DB"
USER=gcallah

BKUP_DIR=.
BKUP_FILE=prd_users.csv
IMP=/usr/local/bin/mongoimport

# Fill the user database:
$IMP --db $DB --collection users --type=csv --headerline --drop --file $BKUP_DIR/$BKUP_FILE $CONNECT_STR --username $USER --password $MONGO_PASSWD
