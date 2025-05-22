#!/bin/bash

USER=datamixmaster
# CONNECT_STR="mongodb+srv://vectorcluster.i8wds.mongodb.net/"
CONNECT_STR="mongodb+srv://datamixmaster.26rvk.mongodb.net/"
if [ -z $DATA_DIR ]
then
    DATA_DIR=/Users/gcallah/Business/APIMixMaster/data
fi
BKUP_DIR=$DATA_DIR/bkup
EXP=/usr/local/bin/mongoexport
IMP=/usr/local/bin/mongoimport

function check_for_passwd {
    if [ -z $MONGO_PASSWD ]
    then
        echo "You must set MONGO_PASSWD in your env before running this script."
        exit 1
    fi
}


declare -a APICollections=("categories" "factors" "APIs" "api_stats" "queries" "reports" "report_destinations")
declare -a GeoCollections=("UNCountries" "USStates" "USCounties" "MSAs" "USDivisions" "USRegions" "UNRegions" "UNSubRegions" "USStatesYearly" "CanProvinces" "CanRegions" "USCensusTracts")
declare -a TimeSeriesCollections=("time_series")
declare -a UserCollections=("auth_keys" "users" "edit_groups" "logins" "security_protocols")
declare -a TextCollections=("CAT_texts" "dmmText")
