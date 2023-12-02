#!/bin/sh
#
# Script to extract commits for client reporting.

export COMMIT_FILE=commits.txt
export CSV_FILE=back_work.csv

if [ -z $1 ]
then
    export START_DATE="10/19/2023"
else
    START_DATE=$1
fi
echo "Getting commits since $START_DATE"

git log --date-order --date=short --since=$START_DATE --grep="Mongo DB backup" --grep="Merge branch" --invert-grep | tail -r > $COMMIT_FILE
echo "Running python commit formatter."
python extract_work.py $COMMIT_FILE  > $CSV_FILE
echo "Adding result to repo."
git add $CSV_FILE
git commit $CSV_FILE -m "Lastest pull of work completed."
git push origin master
