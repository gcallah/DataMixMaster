#!/bin/bash
# Input: A datetime and log file with a datetime prepended to its records.
# Output: Lines that occur after the given datetime.

ERROR="ERROR"
YEAR="([0-9]{4})"
MONTH="(1[0-2]|0[1-9])"
DAY="(3[01]|0[1-9]|[12][0-9])"
HOUR="(2[0-3]|[01][0-9])"
MINUTE="([0-5][0-9])"
SECOND="([0-5][0-9])"
MILLI_SEC="(\.[0-9]+)"


ISO_DT_REGEX="${YEAR}-${MONTH}-${DAY}T${HOUR}:${MINUTE}:${SECOND}(\.${MILLI_SEC})?"


sed -E "s_.*($ISO_DT_REGEX)_\1_" $2 |
  awk -v myvar=$1 '$1 > myvar { x = 1; } x == 1 { print } '
