#!/bin/bash
# This shell script checks log files on one of our servers.

USR=$1
PWD=$2

SERVER_NM=staging

if [ -z "$KOUKOU_HOME" ]
then
   echo "KouKou home directory not found. Not checking logs."
   exit 1
fi

ALERT_DIR=$KOUKOU_HOME/alerts

echo "SSHing to PythonAnywhere."
errors=$(sshpass -p $PWD ssh -o "StrictHostKeyChecking no" $USR@ssh.pythonanywhere.com << EOF
    cd $REMOTE_HOME; $ALERT_DIR/error_check.sh
EOF)

if [ ! -z "$errors" ]
then
    PYTHONPATH=$REMOTE_HOME python $ALERT_DIR/slack.py "(Test) Error logs found on the $SERVER_NM server."
else
    echo "No errors logs found on the $SERVER_NM server."
fi
