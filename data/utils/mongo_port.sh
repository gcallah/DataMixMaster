#!/bin/bash

export db="userDB"
export collect="users"

python3 utils/mongo_port_list.py $db $collect
