#!/bin/bash
# This runs on the production server: fetches new code,
# Installs needed packages, and restarts the server.

touch rebuild
echo "Rebuilding in $PWD ..."

echo "pulling code from $ORIG_BRANCH"
git pull origin $ORIG_BRANCH

echo "activate our virtual env"
source /home/$PA_USER/.virtualenvs/$VENV/bin/activate

echo "Install packages"
pip install --upgrade -r requirements.txt

echo "Going to reboot the webserver"
API_TOKEN=$API_TOKEN pa_reload_webapp.py $PA_DOMAIN

# go back to root project dir
cd $PROJ_DIR
touch reboot
echo "Finished rebuild."
