#!/bin/sh

. ./common.sh

# import a collection to a db

USAGE="imp_csv.sh [db_nm] [collection_name] [import_file]"

if [ $# -ne 3 ]
then
    echo $USAGE
    exit 1
fi

TARG_DB=$1
COLLECT=$2
IMP_FILE=$3

echo "Adding $COLLECT to $TARG_DB"
$IMP --db=$TARG_DB --collection=$COLLECT --type csv --drop --file $IMP_FILE $CONNECT_STR --username $USER --password $MONGO_PASSWD --headerline --columnsHaveTypes
