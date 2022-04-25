#!/bin/sh

# Restores our prod DB to your local mongo instance.

export LOCAL_MONGO=1
BKUP_DIR=bkup
IMP=/usr/local/bin/mongoimport

$IMP --db apiDB --collection categories --drop --file $BKUP_DIR/categories.json
$IMP --db apiDB --collection APIs --drop --file $BKUP_DIR/APIs.json
