#!/bin/bash
# This shell script deploys a new version to our server.

echo "SSHing to PythonAnywhere."
sshpass -p $PA_PWD ssh -o "StrictHostKeyChecking no" $PA_USER@ssh.pythonanywhere.com << EOF
    cd ~/$PROJ_DIR; PROJ_DIR=~/$PROJ_DIR; ORIG_BRANCH=$ORIG_BRANCH API_TOKEN=$PA_API_TOKEN VENV=$VENV PA_USER=$PA_USER PA_DOMAIN=$PA_DOMAIN DB_UPGRADE_SCRIPT=$DB_UPGRADE_SCRIPT ./rebuild.sh
EOF
