#!/bin/bash

echo "Going to remove any lingering apimm-dev container."
docker rm apimm-dev 2> /dev/null || true
echo "Now running docker to spin up the container."
docker run -it -p 8000:8000 -v $PWD:/home/APIMixMaster apimm-dev /bin/bash