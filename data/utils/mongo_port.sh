#!/bin/bash

export db="test_userDB"
export collect="users"

python3 utils/mongo_port_list.py $db $collect $KOUKOU_HOME/data/tmp
