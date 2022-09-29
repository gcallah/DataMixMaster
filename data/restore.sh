#!/bin/sh

# Restores our prod DB to your local mongo instance.

export LOCAL_MONGO=1
BKUP_DIR=bkup
IMP=/usr/local/bin/mongoimport

$IMP --db apiDB --collection categories --drop --file $BKUP_DIR/categories.json
$IMP --db apiDB --collection APIs --drop --file $BKUP_DIR/APIs.json
$IMP --db apiDB --collection countries --drop --file $BKUP_DIR/countries.json
$IMP --db apiDB --collection states --drop --file $BKUP_DIR/states.json
# also do the test database:
$IMP --db test_apiDB --collection categories --drop --file $BKUP_DIR/categories.json
$IMP --db test_apiDB --collection APIs --drop --file $BKUP_DIR/APIs.json
$IMP --db test_apiDB --collection countries --drop --file $BKUP_DIR/countries.json
$IMP --db test_apiDB --collection states --drop --file $BKUP_DIR/states.json
