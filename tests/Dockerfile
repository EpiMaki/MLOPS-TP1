# How to use :
#   By default the port exposed by the container is 5678 but it is configurable
#       by adding --build-arg BACKEND_CONTAINER_PORT=${YOUR_PORT}.
#   Ditto for the BACKEND_CONTAINER_HOST variable which defaults to
#       "house-price-predictor"
#   BE CAREFUL TO BUILD FROM THE PARENT DIRECTORY

FROM python:3.12-alpine

ARG BACKEND_CONTAINER_PORT=5678
ARG BACKEND_CONTAINER_HOST=house-price-predictor

WORKDIR /app/

RUN apk add --no-cache build-base

COPY tests/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY entities ./entities
RUN mkdir tests
COPY tests/test_endpoints.py ./tests

ENV BACKEND_CONTAINER_PORT=${BACKEND_CONTAINER_PORT}
ENV BACKEND_CONTAINER_HOST=${BACKEND_CONTAINER_HOST}

CMD [ "pytest" ]