#!/bin/bash
# This shell script checks log files on one of our servers.

USR=$1
PWD=$2

REMOTE_VENV_WRAPPER_DIR=/home/athenakoukou/.virtualenvs/Africa_venv/bin
REMOTE_VENV="Africa_venv"

SERVER_NM=staging

if [ -z "$KOUKOU_HOME" ]
then
   echo "KouKou home directory not found. Not checking logs."
   exit 1
fi

ALERT_DIR=$KOUKOU_HOME/alerts

init_venv () {
    source $REMOTE_VENV_WRAPPER_DIR/virtualenvwrapper.sh
    workon REMOTE_VENV
}

echo "SSHing to PythonAnywhere."
errors=$(sshpass -p $PWD ssh -o "StrictHostKeyChecking no" $USR@ssh.pythonanywhere.com << EOF
    init_venv
    cd $REMOTE_HOME; $ALERT_DIR/error_check.sh
EOF)

if [ ! -z "$errors" ]
then
    PYTHONPATH=$REMOTE_HOME python $ALERT_DIR/slack.py "(Test) Error logs found on the $SERVER_NM server."
else
    echo "No errors logs found on the $SERVER_NM server."
fi
