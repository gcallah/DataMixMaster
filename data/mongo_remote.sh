#!/bin/sh
if [ -z $MONGO_USER ]
then
    export MONGO_USER=gcallah
fi

if [ -z $MONGO_PASSWD ]
then
    echo "You must set MONGO_PASSWD in your env before running this script."
    exit 1
fi

mongosh "mongodb+srv://koukoumongo1.yud9b.mongodb.net/apiDB" --apiVersion 1 --username $MONGO_USER --password $MONGO_PASSWD
