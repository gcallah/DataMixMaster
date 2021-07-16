#!/bin/bash
# This runs on the production server: fetches new code,
# Installs needed packages, and restarts the server.

touch rebuild

export project_name=athenakoukou
export virtual_env=$2

# get new source code onto the server
git pull origin staging
# install pythonanywhere requirements outside of virtual env
pip install --user --upgrade -r pa_requirements.txt
# activate our virtual env:
source /home/$project_name/.virtualenvs/$virtual_env/bin/activate
# install all of our packages:
pip install --upgrade -r requirements.txt
echo "Going to reboot the webserver"
API_TOKEN=$1 pa_reload_webapp.py $project_name.pythonanywhere.com
touch reboot
