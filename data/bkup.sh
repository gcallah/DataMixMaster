#!/bin/bash
# Backs up key collections from our DB.
# Set UTILS_DIR if you ain't me!
if [ -z $UTILS_DIR ]
then
    export UTILS_DIR="/Users/gcallah/Business/APIMixMaster/data_utils"
fi

. $UTILS_DIR/common.sh

check_for_passwd

for collection in ${APICollections[@]}; do
    echo "Backing up $collection"
    $EXP --collection=$collection --db=apiDB --out=$BKUP_DIR/$collection.json $CONNECT_STR --username $USER --password $MONGO_PASSWD
done

for collection in ${GeoCollections[@]}; do
    echo "Backing up $collection"
    $EXP --collection=$collection --db=geoDB --out=$BKUP_DIR/$collection.json $CONNECT_STR --limit 4000 --username $USER --password $MONGO_PASSWD
done

for collection in ${HMDACollections[@]}; do
    echo "Backing up $collection"
    $EXP --collection=$collection --db=hmdaDB --out=$BKUP_DIR/$collection.json $CONNECT_STR --limit 1000 --username $USER --password $MONGO_PASSWD
done

for collection in ${JournalCollections[@]}; do
    echo "Backing up $collection"
    $EXP --collection=$collection --db=journalDB --out=$BKUP_DIR/$collection.json $CONNECT_STR --username $USER --password $MONGO_PASSWD
done

for collection in ${SFACollections[@]}; do
    echo "Backing up $collection"
    $EXP --collection=$collection --db=sfaDB --out=$BKUP_DIR/$collection.json $CONNECT_STR --username $USER --password $MONGO_PASSWD
done

for collection in ${TimeSeriesCollections[@]}; do
    echo "Backing up $collection"
    $EXP --collection=$collection --db=time_seriesDB --out=$BKUP_DIR/$collection.json $CONNECT_STR --username $USER --password $MONGO_PASSWD
done

for collection in ${UserCollections[@]}; do
    echo "Backing up $collection"
    $EXP --collection=$collection --db=userDB --out=$BKUP_DIR/$collection.json $CONNECT_STR --username $USER --password $MONGO_PASSWD
done

$EXP --collection=USCensusTractsRaw --db=geoDB --out=$BKUP_DIR/USCensusTractsRaw.json $CONNECT_STR --limit 10 --username $USER --password $MONGO_PASSWD

cd $DATA_DIR; git add $BKUP_DIR/*.json; git commit $BKUP_DIR/*.json -m "Mongo DB backup"; git pull origin master; git push origin master
