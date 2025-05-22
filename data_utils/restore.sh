#!/bin/sh
# Restores our prod DB to your local mongo instance.
# Unless your data directory is where mine is, you should set DATA_DIR!
# See `common.sh` for how it is used.

. $KOUKOU_HOME/data_utils/common.sh

export LOCAL_MONGO=1

for collection in ${APICollections[@]}; do
    echo "Restoring $collection"
    $IMP --db=apiDB --collection $collection --drop --file $BKUP_DIR/$collection.json
done

for collection in ${GeoCollections[@]}; do
    echo "Restoring $collection"
    $IMP --db=geoDB --collection $collection --drop --file $BKUP_DIR/$collection.json
done

$IMP --db=geoDB --collection USCensusTractsRaw --drop --file $BKUP_DIR/USCensusTractsRaw.json

for collection in ${TimeSeriesCollections[@]}; do
    echo "Restoring $collection"
    $IMP --db=time_seriesDB --collection $collection --drop --file $BKUP_DIR/$collection.json
done

for collection in ${UserCollections[@]}; do
    echo "Restoring $collection"
    $IMP --db=userDB --collection $collection --drop --file $BKUP_DIR/$collection.json
done

for collection in ${TextCollections[@]}; do
    echo "Restoring $collection"
    $IMP --db=textDB --collection $collection --drop --file $BKUP_DIR/$collection.json
done
