#!/bin/bash

export db="apiDB"
export collect="APIs"
export LOCAL_MONGO=1
# export SERVER_API_PARAM=1

python3 utils/mongo_port_dict.py $db $collect API_ID
