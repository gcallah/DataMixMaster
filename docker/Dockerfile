FROM python:3.7.4

RUN apt-get update && apt-get install -y vim

COPY requirements.txt /requirements.txt
COPY requirements-dev.txt /requirements-dev.txt

RUN pip install --upgrade pip
RUN pip install -r requirements-dev.txt

ENV project APIMixMaster
ENV PYTHONPATH "/home/${project}:${PYTHONPATH}"
ENV FLASK_ENV "development"
ENV API_DATA "data/apis.json"
ENV APIMM_HOST "0.0.0.0"

WORKDIR /home/$project/