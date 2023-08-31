#!/bin/sh

if [ $# -lt 2 ]
then
    echo "Usage: apply_schema.sh [dbName] [schema file without extension]"
    exit 1
fi

db=$1
schema=$(cat $2.json)

echo "use $1;
db.runCommand({collMod: '$2',
validator: {
\$jsonSchema:
$schema
}})
"
