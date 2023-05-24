#!/bin/sh

. $KOUKOU_HOME/data_utils/common.sh

# move a collection to a new db

USAGE="mv_collect.sh [collection_name] [src_db] [targ_db]"
TMP_DIR=/tmp

if [ $# -ne 3 ]
then
    echo $USAGE
    exit 1
fi

COLLECT=$1
SRC_DB=$2
TARG_DB=$3

echo "Fetching $COLLECT from $SRC_DB"
$EXP --collection=$COLLECT --db=$SRC_DB --out=$TMP_DIR/$COLLECT.json $CONNECT_STR --username $USER --password $MONGO_PASSWD
echo "Adding $COLLECT to $TARG_DB"
$IMP --db $TARG_DB --collection=$COLLECT --drop --file $TMP_DIR/$COLLECT.json $CONNECT_STR --username $USER --password $MONGO_PASSWD

echo "You can now drop the original collection in $SRC_DB if you want to."
