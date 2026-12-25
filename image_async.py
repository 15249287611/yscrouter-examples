"""Create an image as a background task. Use this for 4K or several images at once.

    python image_async.py "A lighthouse at dawn"
"""
import os, sys, time

import requests  # pip install requests

BASE = "https://ysc666.xyz/yscrouter/v1"
HEADERS = {"Authorization": f"Bearer {os.environ['YSCROUTER_API_KEY']}"}


def check(r):
    if not r.ok:
        raise SystemExit(f"{r.status_code}: {r.text}")
    return r


prompt = sys.argv[1] if len(sys.argv) > 1 else "A lighthouse at dawn"
task = check(requests.post(f"{BASE}/images", headers=HEADERS, timeout=60, json={
    "model": "banana-pro",
    "prompt": prompt,
    "size": "4K",
    "aspect_ratio": "16:9",
})).json()
print("task id:", task["id"])

while task["status"] not in ("completed", "failed"):
    time.sleep(5)
    task = check(requests.get(f"{BASE}/tasks/{task['id']}", headers=HEADERS, timeout=30)).json()
    print(task["status"], task.get("progress", ""))

if task["status"] == "failed":
    raise SystemExit(f"failed: {task['error']['message']}")
for image in task["data"]:
    print(image["url"])
