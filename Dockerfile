# Copyright © 2020 API MixMaster LLC. All rights reserved.

FROM python:3.8

RUN apt-get update && apt-get install -y vim

COPY requirements/requirements.txt /requirements/requirements.txt
COPY requirements/requirements-dev.txt /requirements/requirements-dev.txt

RUN pip install --upgrade pip
RUN pip install --upgrade -r /requirements/requirements-dev.txt

ENV project APIMixMaster
ENV PYTHONPATH "/home/${project}:${PYTHONPATH}"
ENV FLASK_ENV "development"
ENV API_DATA "data/apis.json"
ENV AQL_DIR "queries"
ENV APIMM_HOST "0.0.0.0"

WORKDIR /home/$project/
