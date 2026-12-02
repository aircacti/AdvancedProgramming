# ai benchmark

import sys
import time
from concurrent.futures import ThreadPoolExecutor

import requests

API = "http://127.0.0.1:8000/analyze_img"

# Wklej tu adresy zdjec, na ktorych testujesz
IMAGE_URLS = [
    "https://i0.wp.com/www.kleszczow.pl/wp-content/uploads/2025/05/Dzien-bibliotekarza-kilka-osob-stoi-obok-siebie.jpg?ssl=1",  # noqa: E501
    "https://thumbs.dreamstime.com/b/small-group-casual-young-peolple-standing-together-full-body-picture-happy-white-background-36841789.jpg",  # noqa: E501
    "https://c8.alamy.com/comp/2JD2KEF/theyre-all-special-in-their-own-way-studio-shot-of-a-small-group-of-people-isolated-on-white-2JD2KEF.jpg",  # noqa: E501
    "https://thumbs.dreamstime.com/b/old-gangster-portrait-machine-gun-dressed-black-posing-his-63956701.jpg",  # noqa: E501
]


def check_urls():
    # Sprawdzamy na starcie, czy adresy w ogole dzialaja.
    # Zwracamy liste tych, ktore sa dobre.
    working = []

    for url in IMAGE_URLS:
        try:
            response = requests.get(url, timeout=15)
        except Exception as error:
            print("[BLAD] " + url)
            print("       nie udalo sie polaczyc ("
                  + type(error).__name__ + ")")
            continue

        if response.status_code != 200:
            print("[BLAD] " + url)
            print("       serwer odpowiedzial kodem "
                  + str(response.status_code))
            continue

        content_type = response.headers.get("Content-Type", "")
        if content_type.startswith("image/") is False:
            print("[BLAD] " + url)
            print("       to nie jest obrazek, tylko: " + content_type)
            continue

        size_kb = len(response.content) // 1024
        print("[OK]   " + url)
        print("       " + content_type + ", " + str(size_kb) + " KB")
        working.append(url)

    return working


def send_request(image_url):
    start = time.time()
    response = requests.get(API, params={"url": image_url}, timeout=300)
    return time.time() - start, response.status_code


def main():
    if len(sys.argv) > 1:
        count = int(sys.argv[1])
    else:
        count = 10

    print("Sprawdzam adresy zdjec:")
    working_urls = check_urls()
    print("")

    if len(working_urls) == 0:
        print("Zaden adres nie dziala, przerywam.")
        return

    print("Wysylam " + str(count) + " zadan naraz, uzywajac "
          + str(len(working_urls)) + " zdjec")

    # Rozdzielamy zadania po zdjeciach po kolei: 1, 2, 3, 4, 1, 2, 3, 4...
    urls_to_send = []
    for i in range(count):
        urls_to_send.append(working_urls[i % len(working_urls)])

    start = time.time()
    with ThreadPoolExecutor(max_workers=count) as pool:
        results = list(pool.map(send_request, urls_to_send))
    total = time.time() - start

    times = []
    ok = 0
    for request_time, status in results:
        times.append(request_time)
        if status == 200:
            ok = ok + 1

    print("")
    print("Udanych:            " + str(ok) + " z " + str(count))
    print("Czas calosci:       " + str(round(total, 2)) + " s")
    print("Najdluzsze zadanie: " + str(round(max(times), 2)) + " s")
    average = sum(times) / len(times)
    print("Srednio na zadanie: " + str(round(average, 2)) + " s")


if __name__ == "__main__":
    main()
