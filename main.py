import json
import os
import uuid

import pika
import uvicorn
from fastapi import FastAPI

from detector import analyze_image

app = FastAPI()

QUEUE_NAME = "images"
RESULTS_FOLDER = "results"


def send_to_queue(job_id, url):
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host="localhost"))
    channel = connection.channel()

    channel.queue_declare(queue=QUEUE_NAME, durable=True)

    message = json.dumps({"id": job_id, "url": url})
    channel.basic_publish(exchange="", routing_key=QUEUE_NAME, body=message)

    connection.close()


@app.get("/analyze_img_sync")
def analyze_img_sync(url: str):
    people, image = analyze_image(url)
    return {"people": people}


@app.get("/analyze_img")
def analyze_img(url: str):
    job_id = str(uuid.uuid4())
    send_to_queue(job_id, url)
    return {"id": job_id, "url": url}


@app.get("/check")
def check(id: str):
    os.makedirs(RESULTS_FOLDER, exist_ok=True)

    for file_name in os.listdir(RESULTS_FOLDER):
        if file_name.startswith(id + "-"):
            last_part = file_name.split("-")[-1]
            people = last_part.split(".")[0]
            return {"id": id, "status": "done", "people": int(people)}

    return {"id": id, "status": "pending"}


if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
