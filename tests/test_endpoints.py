#!/usr/bin/env python

import os
import requests
from typing import Any

import sys
sys.path.append(".")
sys.path.append("..")
from entities import house_price_predictor as hpp

API_URL = f"http://{os.environ.get("BACKEND_CONTAINER_HOST")}:{os.environ.get("BACKEND_CONTAINER_PORT")}/"

def get(endpoint: str | None = None) -> requests.Response:
    endpoint = (endpoint or "").lstrip("/")

    return requests.get(API_URL + endpoint)

def post(endpoint: str | None = None,
         /,
         data: Any | None = None,
         json: Any | None = None) -> requests.Response:
    endpoint = (endpoint or "").lstrip("/")

    return requests.post(API_URL + endpoint, data=data, json=json)

def test_root():
    response = get()

    assert response.json() == "Hello World!"

def test_predict():
    response = post("predict", data=hpp.Inputs(size=10, nb_rooms=3, garden=1).model_dump_json())

    assert type(hpp.Prediction.model_validate(response.json())) == hpp.Prediction