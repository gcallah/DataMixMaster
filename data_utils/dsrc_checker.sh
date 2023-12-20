#!/bin/sh
# this should be run on your local database!
export LOCAL_MONGO=1

python dsrc_checker.py 2> dsrc_errors.txt
