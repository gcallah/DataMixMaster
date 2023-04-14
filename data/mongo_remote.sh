#!/bin/sh
USER=gcallah

if [ -z $MONGO_PASSWD ]
then
    echo "You must set MONGO_PASSWD in your env before running this script."
    exit 1
fi

mongosh "mongodb+srv://koukoumongo1.yud9b.mongodb.net/apiDB" --apiVersion 1 --username $USER --password $MONGO_PASSWD
