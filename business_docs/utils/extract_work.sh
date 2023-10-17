#!/bin/sh
#
# Script to extract commits for client reporting.

if [ -z $1 ]
then
    export START_DATE="05/01/2023"
else
    START_DATE=$1
fi
echo "Getting commits since $START_DATE"

git log --date-order --date=short --since=$START_DATE --grep="Mongo DB backup" --grep="Merge branch" --invert-grep | tail -r > commits.txt
