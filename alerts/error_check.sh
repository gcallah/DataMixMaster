#!/bin/sh

LOG_FILE=$1
SERVER_NM=$2

lines=$(grep "ERROR" $LOG_FILE)

if [ ! -z "$lines" ]
then
    python slack.py "Error logs found on $SERVER_NM server."
fi
