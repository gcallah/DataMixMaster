#!/bin/bash
# Greps a comma-separated list of log files for error-level logs.

ERROR="ERROR"

for file in ${LOG_FILES//,/ }
do
    echo $file
    grep $ERROR $file
done
