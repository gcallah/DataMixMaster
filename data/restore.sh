#!/bin/sh

. ./common.sh

# Restores our prod DB to your local mongo instance.

export LOCAL_MONGO=1

for collection in ${APICollections[@]}; do
    echo "Restoring $collection"
    $IMP --db=apiDB --collection $collection --drop --file $BKUP_DIR/$collection.json
    # also do the test database:
    $IMP --db=test_apiDB --collection $collection --drop --file $BKUP_DIR/$collection.json
done

for collection in ${UserCollections[@]}; do
    echo "Restoring $collection"
    $IMP --db=userDB --collection $collection --drop --file $BKUP_DIR/$collection.json
    # also do the test database:
    $IMP --db=test_userDB --collection $collection --drop --file $BKUP_DIR/$collection.json
done

for collection in ${TimeSeriesCollections[@]}; do
    echo "Restoring $collection"
    $IMP --db=time_seriesDB --collection $collection --drop --file $BKUP_DIR/$collection.json
    # also do the test database:
    $IMP --db=test_time_seriesDB --collection $collection --drop --file $BKUP_DIR/$collection.json
done
