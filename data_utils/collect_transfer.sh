#!/bin/bash

IMP=mongoimport
EXP=mongoexport
TO_DB=false
MONGO_USER="gcallah"
CONNECT_STR="mongodb+srv://koukoumongo1.yud9b.mongodb.net/$DB"
PASSWORD="$MONGO_PASSWD"
REMOTE_CONNECT="$CONNECT_STR --username $MONGO_USER --password $MONGO_PASSWD"
DROP=""
TMP_DIR=/tmp

# The t flag exports locally and then sends to the database, while without the flag it does the opposite.
# The r flag adds the drop functionality.
# The d flag specifies the DB.
# The c flag specifies the collection.

while getopts 'trd:c:' OPTION; do
	case "$OPTION" in
		t)
			TO_DB=true
			;;
		r)
			DROP="--drop"
			;;
		d)
			DB=($OPTARG)
			;;
		c)
			COLLECTION=($OPTARG)
			;;
	esac
done

FILE_PATH=$TMP_DIR/$COLLECTION.csv
DB_COL="--db $DB --collection $COLLECTION"
EXP_CMD="$DB_COL --out=$FILE_PATH"
IMP_CMD="$DB_COL --type "json" $DROP --file $FILE_PATH"

if [ $TO_DB = true ] ; then
	$EXP $EXP_CMD
	$IMP $REMOTE_CONNECT $IMP_CMD
else
	$EXP $REMOTE_CONNECT $EXP_CMD
	$IMP $IMP_CMD
fi
