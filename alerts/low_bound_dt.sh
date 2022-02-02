#!/bin/bash
# Input: A datetime and log file with a datetime prepended to its records.
# Output: Lines that occur after the given datetime.

ERROR="ERROR"
LOG_PREFIX='|'


grep "$LOG_PREFIX" $2 |
  sed -E "s:.*\\$LOG_PREFIX::" |
  awk -v myvar=$1 '$1 > myvar { x = 1; } x == 1 { print; }'
