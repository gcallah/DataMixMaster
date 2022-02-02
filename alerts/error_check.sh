#!/bin/bash
# Greps a comma-separated list of log files for error-level logs.

ALERTS_DIR=$KOUKOU_HOME/alerts
LAST_ERR_LOG=$ALERTS_DIR/last_err_log.txt

ERROR="ERROR"

lb=$(head -n 1 $LAST_ERR_LOG)

for f in ${LOG_FILES//,/ }
do
  echo $f
  source $ALERTS_DIR/low_bound_dt.sh $lb $f |
    grep $ERROR |
    sort
done

source $ALERTS_DIR/last_dt.sh ${LOG_FILES//,/ } > $LAST_ERR_LOG
