#!/bin/bash
# This shell script checks log files on one of our servers.

USR=$1
PWD=$2
REMOTE_VENV=$3
SERVER_NM=$4

REMOTE_VENV_WRAP="/home/$USR/.virtualenvs/$REMOTE_VENV/bin/virtualenvwrapper.sh"

if [ -z "$KOUKOU_HOME" ]
then
   echo "KouKou home directory not found. Not checking logs."
   exit 1
fi

ALERT_DIR=$KOUKOU_HOME/alerts

echo "SSHing to check $SERVER_NM for errors."
errors=$(sshpass -p $PWD ssh -o "StrictHostKeyChecking no" $USR@ssh.pythonanywhere.com << EOF
    # init the server's virtual env
    source $REMOTE_VENV_WRAP
    workon $REMOTE_VENV
    cd $REMOTE_HOME; $ALERT_DIR/error_check.sh
EOF)

if [ ! -z "$errors" ]
then
    echo "errors found: $errors"
    PYTHONPATH=$KOUKOU_HOME python $ALERT_DIR/slack.py "Error logs found on the $SERVER_NM server."
else
    echo "No errors logs found on the $SERVER_NM server."
fi
