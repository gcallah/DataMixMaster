#!/bin/sh

export PROJ_DIR=${KOUKOU_HOME:-"/home/sfadashboard/APIMixMaster"}
export PYTHONPATH=${PYTHONPATH:-$PROJ_DIR}
export SENDER=${REPORT_SENDER:-"koukoureports@gmail.com"}
export SMTP_SERV_HOST=${SMTP_SERV_HOST:-"smtp.gmail.com"}
export SENDER_PW=${REPORT_SENDER_PW}
export USER_DB_FILE=${USER_DB_FILE}
export DATA_DIR="$PROJ_DIR/data"

python3 user_info.py