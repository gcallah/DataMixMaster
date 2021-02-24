
export PROJ_DIR=${PROJ_DIR:-"/home/sfadashboard/APIMixMaster"}

cd $PROJ_DIR

sh scripts/covid_unemp.sh states.csv
sh scripts/hmda.sh states.csv
