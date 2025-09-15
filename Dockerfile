# How to use :
#   By default the port exposed by the container is 5678 but it is configurabl
#       by adding --build-arg PORT=${YOUR_PORT}.

FROM python:3.12-alpine

ARG PORT=5678

WORKDIR /app/

RUN apk add --no-cache build-base

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY entities ./entities
COPY main.py .
COPY regression.joblib .

ENV PORT=${PORT}
EXPOSE ${PORT}

CMD [ "fastapi", "run", "main.py", "--port=${PORT}" ]