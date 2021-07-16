#!/bin/bash
# This runs on the production server: fetches new code,
# Installs needed packages, and restarts the server.

touch rebuild

# get new source code onto the server
git pull origin staging
# install pythonanywhere requirements outside of virtual env
pip install --user --upgrade -r pa_requirements.txt
# activate our virtual env:
source /home/$PROJECT_NAME/.virtualenvs/$VIRTUAL_ENV/bin/activate
# install all of our packages:
pip install --upgrade -r requirements.txt
echo "Going to reboot the webserver"
API_TOKEN=$API_TOKEN pa_reload_webapp.py $SUBDOMAIN.pythonanywhere.com
touch reboot
