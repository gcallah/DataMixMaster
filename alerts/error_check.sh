#!/bin/bash
# Greps a comma-separated list of log files for error-level logs.

ERROR="ERROR"

lb=$(head -n 1 last_err_log.txt)

for f in ${LOG_FILES//,/ }
do
  echo $f
  source low_bound_dt.sh $lb $f |
    grep $ERROR |
    sort
done

source last_dt.sh ${LOG_FILES//,/ } > last_err_log.txt
