import cv2
import numpy as np
import requests

hog = cv2.HOGDescriptor()
hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())


def analyze_image(url):
    response = requests.get(url, timeout=30)
    file_bytes = np.frombuffer(response.content, dtype=np.uint8)
    image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

    if image is None:
        raise ValueError("Adres nie ma obrazka: " + url)

    height = int(image.shape[0] * 640 / image.shape[1])
    image = cv2.resize(image, (640, height))

    boxes, weights = hog.detectMultiScale(image, winStride=(8, 8))

    for x, y, w, h in boxes:
        cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)

    return len(boxes), image
