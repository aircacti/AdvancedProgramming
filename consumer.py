import json
import os

import cv2
import pika

from detector import analyze_image

QUEUE_NAME = "images"
RESULTS_FOLDER = "results"


def get_extension(url):
    path = url.split("?")[0]
    extension = path.split(".")[-1].lower()

    if extension in ["jpg", "jpeg", "png", "bmp"]:
        return extension

    return "jpg"


def handle_message(channel, method, properties, body):
    job = json.loads(body)
    print("Dostalem prace " + job["id"])

    try:
        people, image = analyze_image(job["url"])
    except Exception as error:
        print("Blad przy " + job["id"] + ": " + str(error))
        channel.basic_ack(delivery_tag=method.delivery_tag)
        return

    file_name = job["id"] + "-" + str(people) + "." + get_extension(job["url"])
    cv2.imwrite(os.path.join(RESULTS_FOLDER, file_name), image)
    print("Zapisalem " + file_name + ", wykryte osoby: " + str(people))

    channel.basic_ack(delivery_tag=method.delivery_tag)


os.makedirs(RESULTS_FOLDER, exist_ok=True)

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host="localhost"))
channel = connection.channel()
channel.queue_declare(queue=QUEUE_NAME, durable=True)

channel.basic_qos(prefetch_count=1)
channel.basic_consume(queue=QUEUE_NAME, on_message_callback=handle_message)

print("Czekam na prace. Zatrzymanie: Ctrl+C")
channel.start_consuming()
