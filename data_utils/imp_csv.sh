#!/bin/sh

. $KOUKOU_HOME/data_utils/common.sh

# import a collection to a db

USAGE="imp_csv.sh [db_nm] [collection_name] [import_file] [opt:cols_have_types] [opt:drop_collection]"

if [ $# -lt 3 ]
then
    echo "Usage: $USAGE"
    exit 1
fi

TARG_DB=$1
COLLECT=$2
IMP_FILE=$3

COLS_HAVE_TYPES=""
if [ $# -gt 3 ]
then
    COLS_HAVE_TYPES="--columnsHaveTypes"
fi
DROP=""
if [ $# -gt 4 ]
then
    DROP="--drop"
fi

echo "Adding $COLLECT to $TARG_DB"
$IMP --db=$TARG_DB --collection=$COLLECT --type csv $DROP --file $IMP_FILE $CONNECT_STR --username $USER --password $MONGO_PASSWD --headerline $COLS_HAVE_TYPES
