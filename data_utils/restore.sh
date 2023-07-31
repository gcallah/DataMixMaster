#!/bin/sh

. $KOUKOU_HOME/data_utils/common.sh

# Restores our prod DB to your local mongo instance.

export LOCAL_MONGO=1
<<<<<<< HEAD
=======

>>>>>>> 4eb738768b3d145b1091990f2d4b102a03b84c3c
for collection in ${APICollections[@]}; do
    echo "Restoring $collection"
    $IMP --db=apiDB --collection $collection --drop --file $BKUP_DIR/$collection.json
done
<<<<<<< HEAD
=======

>>>>>>> 4eb738768b3d145b1091990f2d4b102a03b84c3c
for collection in ${GeoCollections[@]}; do
    echo "Restoring $collection"
    $IMP --db=geoDB --collection $collection --drop --file $BKUP_DIR/$collection.json
done
<<<<<<< HEAD
=======

>>>>>>> 4eb738768b3d145b1091990f2d4b102a03b84c3c
$IMP --db=geoDB --collection USCensusTractsRaw --drop --file $BKUP_DIR/USCensusTractsRaw.json

for collection in ${HMDACollections[@]}; do
    echo "Restoring $collection"
    $IMP --db=hmdaDB --collection $collection --drop --file $BKUP_DIR/$collection.json
done

for collection in ${TimeSeriesCollections[@]}; do
    echo "Restoring $collection"
    $IMP --db=time_seriesDB --collection $collection --drop --file $BKUP_DIR/$collection.json
done

for collection in ${UserCollections[@]}; do
    echo "Restoring $collection"
    $IMP --db=userDB --collection $collection --drop --file $BKUP_DIR/$collection.json
done
