#!/bin/bash
# This runs on the production server: fetches new code,
# Installs needed packages, and restarts the server.

touch rebuild

# get new source code onto the server
git pull origin $ORIG_BRANCH
# activate our virtual env:
source /home/$PA_USER/.virtualenvs/$VENV/bin/activate
# install all of our packages:
pip install --upgrade -r requirements.txt
echo "Going to reboot the webserver"
API_TOKEN=$API_TOKEN pa_reload_webapp.py $SUBDOMAIN.pythonanywhere.com
touch reboot
