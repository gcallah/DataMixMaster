#!/bin/bash
# This shell script checks log files on one of our servers.

USR=$1
PWD=$2

KOUKOU_HOME=/home/athenakoukou/APIMixMaster

echo "SSHing to PythonAnywhere."
sshpass -p $PWD ssh -o "StrictHostKeyChecking no" $USR@ssh.pythonanywhere.com << EOF
    cd $KOUKOU_HOME; ./alerts/error_check.sh
EOF
