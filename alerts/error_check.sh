#!/bin/bash
# Greps a comma-separated list of log files for error-level logs.

ERROR="ERROR"

errors=$(grep $ERROR ${LOG_FILES//,/ })

echo $errors
