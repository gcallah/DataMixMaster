#!/bin/sh

# Script to add a new server to our system.
# For the moment it is directed at PythonAnywhere.

if [ -z "$1" ]
then
    echo "Must pass repo to clone as first argument."
    exit 1
fi
if [ -z "$2" ]
then
    echo "Must pass target directory as the second argument."
    exit 1
fi

repo_to_clone=$1
target_dir=$2

echo "Cloning repo..."
git clone $repo_to_clone $target_dir

echo "Gifting new server the default env..."
cp default_env $target_dir/.env
