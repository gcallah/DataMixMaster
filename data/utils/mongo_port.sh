#!/bin/bash

export db="apiDB"
export collect="categories"
export LOCAL_MONGO=0
export SERVER_API_PARAM=1

python3 utils/mongo_port_list.py $db $collect $KOUKOU_HOME/data/tmp
