#!/bin/bash
# This shell script deploys a new version to our server.

export project_name=APIMixMaster
export user_name=sfadashboard

echo "SSHing to PythonAnywhere."
sshpass -p $1 ssh -o "StrictHostKeyChecking no" $user_name@ssh.pythonanywhere.com << EOF
    cd ~/$project_name; ~/$project_name/rebuild.sh $2
EOF
