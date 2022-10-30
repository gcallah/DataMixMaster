#!/bin/bash
# This shell script deploys a new version to a server.

PROD_DIRS=APIMixMasterProd
STAGING_DIRS=DataMixMasterStaging
# The following MAY be a security concern... we can hide it if necessary:
API_TOKEN=b3491d4481acb8ea8beba4443d6fa4ea9e9ffb0e

if [ -z "$PA_PWD" ]
then
    echo "The PythonAnywhere password var (PA_PWD) must be set in the env."
    exit 1
fi

if [ -z "$1" ]
then
    echo "Must choose prod, staging, or SFA for deployment target."
    exit 1
else
    # no support for SFA at the moment!
    TARGET=$1
    if [ "$TARGET" == "prod" ]
    then
        PROJ_DIR=$PROD_DIRS
        VENV=$PROD_DIRS
        PA_DOMAIN="api.koukoudata.com"
    else
        PROJ_DIR=$STAGING_DIRS
        VENV=$STAGING_DIRS
        PA_DOMAIN="athenakoukou.pythonanywhere.com"
    fi
fi
echo $PROJ_DIR
echo $PA_DOMAIN

if [ -z "$2" ]
then
    PA_USER='athenakoukou'
else
    PA_USER=$2
fi
echo $PA_USER

echo "SSHing to PythonAnywhere."
sshpass -p $PA_PWD ssh -o "StrictHostKeyChecking no" $PA_USER@ssh.pythonanywhere.com << EOF
    cd ~/$PROJ_DIR; PROJ_DIR=~/$PROJ_DIR API_TOKEN=$API_TOKEN VENV=$VENV PA_DOMAIN=$PA_DOMAIN ./rebuild.sh
EOF
