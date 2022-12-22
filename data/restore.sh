#!/bin/sh

# Restores our prod DB to your local mongo instance.

export LOCAL_MONGO=1
BKUP_DIR=bkup
IMP=/usr/local/bin/mongoimport

declare -a APICollections=("categories" "APIs" "countries" "states", "api_stats" "queries")
declare -a UserCollections=("auth_keys" "users")

for collection in ${APICollections[@]}; do
    echo "Restoring $collection"
    $IMP --db apiDB --collection $collection --drop --file $BKUP_DIR/$collection.json
    # also do the test database:
    $IMP --db test_apiDB --collection $collection --drop --file $BKUP_DIR/$collection.json
done

for collection in ${UserCollections[@]}; do
    echo "Restoring $collection"
    $IMP --db userDB --collection $collection --drop --file $BKUP_DIR/$collection.json
    # also do the test database:
    $IMP --db test_userDB --collection $collection --drop --file $BKUP_DIR/$collection.json
done
