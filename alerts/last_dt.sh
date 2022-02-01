#!/bin/bash
# Input: any number of files
# Output: the latest ISO-Formatted datetime found in the input files

ERROR='ERROR'
LOG_PREFIX='|'

grep "$LOG_PREFIX" $@ |
  sed -E "s:.*\\${LOG_PREFIX}::" |
  sort |
  tail -n1 |
  awk '{print $1;}'
