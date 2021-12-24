#!/bin/bash

export db="test_apiDB"
export collect="categories"

python3 utils/mongo_port_list.py $db $collect $KOUKOU_HOME/data/tmp
