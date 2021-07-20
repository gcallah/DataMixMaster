# Migrates the Prod DB to the newest alembic version.
# Run by Travis-CI

export KOUKOU_HOME=${KOUKOU_HOME:-"/home/athenakoukou/APIMixMasterProd"}

cd user_auth

echo $PWD

PYTHONPATH=$KOUKOU_HOME USER_DB_FILE=user_prod.db make db_upgrade
