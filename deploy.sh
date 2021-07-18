#!/bin/bash
# This shell script deploys a new version to our server.

echo "SSHing to PythonAnywhere."
sshpass -p $PA_PWD ssh -o "StrictHostKeyChecking no" $PA_USER@ssh.pythonanywhere.com << EOF
    cd ~/$PROJ_DIR; ORIG_BRANCH=$ORIG_BRANCH API_TOKEN=$PA_API_TOKEN VIRTUAL_ENV=$VENV PA_USER=$PA_USER SUBDOMAIN=$SUBDOMAIN ./rebuild.sh
EOF
