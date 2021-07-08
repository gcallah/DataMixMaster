# Migrates the Prod DB to the newest alembic version.
# Run by Travis-CI

# sleep long enough for travis to finish deploy
sleep 120

cd user_auth

echo $PWD

USER_DB_FILE=user_prod.db make db_upgrade
