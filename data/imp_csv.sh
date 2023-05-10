#!/bin/sh

. ./common.sh

# import a collection to a db

USAGE="imp_csv.sh [collection_name] [db_nm] [import_file]"

if [ $# -ne 3 ]
then
    echo $USAGE
    exit 1
fi

COLLECT=$1
TARG_DB=$2
IMP_FILE=$3

echo "Adding $COLLECT to $TARG_DB"
$IMP --db $TARG_DB --collection=$COLLECT --drop --file $IMP_FILE $CONNECT_STR --username $USER --password $MONGO_PASSWD
