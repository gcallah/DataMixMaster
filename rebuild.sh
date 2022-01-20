#!/bin/bash
# This runs on the production server: fetches new code,
# Installs needed packages, and restarts the server.

touch rebuild
echo "Rebuilding in $PWD ..."

echo "Reverting changes made to the staging DB"
git checkout user_auth/user_staging.db

echo "pulling code from $ORIG_BRANCH"
git pull origin $ORIG_BRANCH

echo "updating web submodule"
cd $PROJ_DIR/web
# TODO: consider making the branch value an env var
git pull origin main
cd $PROJ_DIR

echo "activate our virtual env"
source /home/$PA_USER/.virtualenvs/$VENV/bin/activate

echo "Install packages"
pip install --upgrade -r requirements.txt

if [[ ! -z ${WHICH_USER_DB} ]]; then
  echo "Migrating the DB"
  cd $PROJ_DIR/user_auth
  PYTHONPATH=$PROJ_DIR USER_DB_FILE=$WHICH_USER_DB make db_upgrade
  cd $PROJ_DIR
fi

echo "Going to reboot the webserver"
API_TOKEN=$API_TOKEN pa_reload_webapp.py $PA_DOMAIN

# go back to root project dir
cd $PROJ_DIR
touch reboot
echo "Finished rebuild."
