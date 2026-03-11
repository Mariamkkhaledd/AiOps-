import requests
import random
import time

base_url = "http://127.0.0.1:8000"

endpoints = [
    "/normal",
    "/slow",
    "/error"
]

for i in range(500):
    endpoint = random.choice(endpoints)

    try:
        r = requests.get(base_url + endpoint)
        print(f"{endpoint} -> {r.status_code}")
    except Exception as e:
        print("Request failed:", e)

    time.sleep(0.05)