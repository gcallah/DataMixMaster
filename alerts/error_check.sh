#!/bin/sh

LOG_FILE=/home/athenakoukou/test_err_file.txt
SERVER_NM=staging

if [ -z "$KOUKOU_HOME" ]
then
   echo "KouKou home directory not found. Not checking logs."
   exit 1
fi

PYTHONPATH=$KOUKOU_HOME
ALERT_DIR = $KOUKOU_HOME/alerts

lines=$(grep "ERROR" $LOG_FILE)


if [ ! -z "$lines" ]
then
    python $ALERT_DIR/slack.py "(Test) Error logs found on the $SERVER_NM server."
else
    echo "No errors logs found on the $SERVER_NM server."
fi
