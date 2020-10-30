# Copyright © 2020 API MixMaster LLC. All rights reserved.

FROM python:3.9

RUN apt-get update && apt-get install -y vim

COPY requirements/prod.txt /requirements/
COPY requirements/dev.txt /requirements/

RUN pip install --upgrade pip
RUN pip install -r requirements/dev.txt

ENV project APIMixMaster
ENV PYTHONPATH "/home/${project}:${PYTHONPATH}"
ENV FLASK_ENV "development"
ENV API_DATA "data/apis.json"
ENV JOIN_SPECS_DIR "join_specs"
ENV APIMM_HOST "0.0.0.0"

WORKDIR /home/$project/