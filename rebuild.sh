#!/bin/bash
# This runs on PythonAnywhere servers: fetches new code,
# Installs needed packages, and restarts the server.

touch rebuild
echo "Rebuilding..."

echo "Pulling code from master"
git pull origin master

echo "Activate our virtual env"
source /home/$PA_USER/.virtualenvs/$VENV/bin/activate

echo "Install packages"
pip install --upgrade -r requirements.txt

echo "Going to reboot the webserver for $PA_DOMAIN"
pa_reload_webapp.py $PA_DOMAIN

touch reboot
echo "Finished rebuild."
