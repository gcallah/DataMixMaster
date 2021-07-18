#!/bin/bash
# This shell script deploys a new version to our server.

export project_name=APIMixMaster

echo "SSHing to PythonAnywhere."
sshpass -p $PA_PWD ssh -o "StrictHostKeyChecking no" $PA_USER@ssh.pythonanywhere.com << EOF
    cd ~/$project_name; API_TOKEN=$PA_API_TOKEN VIRTUAL_ENV=$VENV PROJECT_NAME=$PA_USER SUBDOMAIN=$SUBDOMAIN ~/$PROJ_DIR/rebuild.sh
EOF
