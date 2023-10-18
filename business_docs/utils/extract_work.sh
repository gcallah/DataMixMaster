#!/bin/sh
#
# Script to extract commits for client reporting.

export COMMIT_FILE=commits.txt

if [ -z $1 ]
then
    echo "Must pass 'b' or 'f' to determine backend or frontend."
    exit 1
else
    export back_or_front=$1
fi
if [ -z $2 ]
then
    export START_DATE="05/01/2023"
else
    START_DATE=$1
fi
echo "Getting commits since $START_DATE"

if [ $back_or_front == 'b' ]
then
    export rev_command="tail -r"
    export csvfile="back_work.csv"
else
    export rev_command="tac"
    export csvfile="front_work.csv"
fi

git log --date-order --date=short --since=$START_DATE --grep="Mongo DB backup" --grep="Merge branch" --invert-grep | $rev_command > $COMMIT_FILE
echo "Running python commit formatter."
python extract_work.py $COMMIT_FILE  > $csvfile
