#!/bin/bash
# This runs on PythonAnywhere servers: fetches new code,
# Installs needed packages, and restarts the server.
set -e  # exit on errors

touch rebuild
echo "Rebuilding $PA_DOMAIN"

echo "Pulling code from master"
git pull origin master

echo "Activate the virtual env $VENV for user $PA_USER"
source /home/$PA_USER/.virtualenvs/$VENV/bin/activate

echo "Uninstalling backendcore"
yes | pip uninstall backendcore

echo "Install packages"
pip install --upgrade -r requirements.txt

echo "Getting proper journal version"
git submodule update

echo "Going to reboot the webserver using $API_TOKEN"
pa_reload_webapp.py $PA_DOMAIN

touch reboot
echo "Finished rebuild."

echo "Querying APIData to preload cache"
curl -X 'GET' "https://$PA_DOMAIN/APIData" > /dev/null
