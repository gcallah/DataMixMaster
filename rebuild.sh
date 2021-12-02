#!/bin/bash
# This runs on the production server: fetches new code,
# Installs needed packages, and restarts the server.

touch rebuild
echo "Rebuilding in $PWD ..."

echo "Reverting changes made to the staging DB"
git checkout user_auth/user_staging.db

echo "pulling code from $ORIG_BRANCH"
git pull origin $ORIG_BRANCH

echo "activate our virtual env"
source /home/$PA_USER/.virtualenvs/$VENV/bin/activate

echo "Install packages"
pip install --upgrade -r requirements.txt

if [[ ! -z ${DB_UPGRADE_SCRIPT} ]]; then
  echo "Migrating the DB"
  source $DB_UPGRADE_SCRIPT
fi

echo "Going to reboot the webserver"
if [ $PA_DOMAIN == "sfadashboard.pythonanywhere.com" ]
then
  echo "API_TOKEN=" $API_TOKEN
fi
API_TOKEN=$API_TOKEN pa_reload_webapp.py $PA_DOMAIN

# go back to root project dir
cd $PROJ_DIR
touch reboot
echo "Finished rebuild."
