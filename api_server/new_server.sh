#!/bin/sh

# Script to add a new server to our system.
# For the moment it is directed at PythonAnywhere.

PA_USER=athenakoukou

if [ -z "$PA_PWD" ]
then
    echo "PA_PWD must be set in your env."
    exit 1
fi

if [ -z "$1" ]
then
    echo "Must pass target directory as the first argument."
    exit 1
fi
target_dir=$1

if [ -z "$2" ]
then
    repo_to_clone="git@github.com:AthenaKouKou/APIMixMaster.git"
else
    repo_to_clone="$2"
fi

echo "SSHing to PythonAnywhere."
sshpass -p $PA_PWD ssh -o "StrictHostKeyChecking no" $PA_USER@ssh.pythonanywhere.com << EOF
    echo "Cloning repo..."
    git clone $repo_to_clone $target_dir

    echo "Gifting new server the default env..."
    cp default_env $target_dir/.env
EOF
