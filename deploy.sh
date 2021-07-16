#!/bin/bash
# This shell script deploys a new version to our server.

export project_name=APIMixMaster

echo "SSHing to PythonAnywhere."
sshpass -p $1 ssh -o "StrictHostKeyChecking no" $3@ssh.pythonanywhere.com << EOF
    cd ~/$project_name; ~/$project_name/rebuild.sh $2 $4
EOF
