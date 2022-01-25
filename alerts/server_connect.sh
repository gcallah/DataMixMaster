#!/bin/bash
# This shell script checks log files on one of our servers.

USR=$1
PWD=$2

echo "SSHing to PythonAnywhere."
sshpass -p $PWD ssh -o "StrictHostKeyChecking no" $USR@ssh.pythonanywhere.com << EOF
    ./error_check.sh /home/athenakoukou/test_err_file.txt staging
EOF
