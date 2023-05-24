#!/bin/sh

# Fills cloud test DB with prod data.

. $KOUKOU_HOME/data_utils/common.sh

DB='test_apiDB'

# Fill the cloud test database:
$IMP --db $DB --collection categories --drop --file $BKUP_DIR/categories.json $CONNECT_STR --username $USER --password $MONGO_PASSWD
$IMP --db $DB --collection APIs --drop --file $BKUP_DIR/APIs.json $CONNECT_STR --username $USER --password $MONGO_PASSWD
