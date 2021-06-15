#!/bin/bash
# This runs on the production server: fetches new code,
# Installs needed packages, and restarts the server.

touch rebuild

export project_name=sfadashboard

# get new source code onto the server
git pull origin staging
# activate our virtual env:
source /home/$project_name/.virtualenvs/APIMM_venv/bin/activate
# install all of our packages:
pip install --upgrade -r requirements.txt
echo "initializing database if it is not already initialized"
python data/db_builder.py
echo "Going to reboot the webserver"
API_TOKEN=$1 pa_reload_webapp.py $project_name.pythonanywhere.com
touch reboot
