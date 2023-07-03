#!/bin/sh

. $KOUKOU_HOME/data_utils/common.sh

# import a collection to a db

USAGE="imp_census.sh [import_file] [opt:drop_collection]"

if [ $# -lt 1 ]
then
    echo "Usage: $USAGE"
    exit 1
fi

TARG_DB=geoDB
COLLECT=USCensusTracts
IMP_FILE=$1

DROP=""
if [ $# -gt 1 ]
then
    DROP="--drop"
fi

echo "Adding $COLLECT to $TARG_DB"
$IMP --db=$TARG_DB --collection=$COLLECT --type=csv $DROP --file=$IMP_FILE $CONNECT_STR --username=$USER --password=$MONGO_PASSWD --fieldFile=../raw_data/CensusHdr.txt --columnsHaveTypes --ignoreBlanks
