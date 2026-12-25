"""Create a video with yscRouter, wait for it, and save it.

    python video.py "A paper boat drifting down a rainy street, cinematic"
    python video.py "The flower slowly opens" --first https://example.com/first.png
    python video.py --task task_abc123      # pick up a task you already paid for
"""
import argparse, os, time

import requests  # pip install requests

BASE = "https://ysc666.xyz"
HEADERS = {"Authorization": f"Bearer {os.environ['YSCROUTER_API_KEY']}"}


def check(r):
    if not r.ok:
        raise SystemExit(f"{r.status_code}: {r.text}")
    return r


def submit(body):
    # Never retry this call blindly: if the first one got through, a second one is a second charge.
    return check(requests.post(f"{BASE}/v1/videos", headers=HEADERS, json=body, timeout=60)).json()


def wait(task_id):
    while True:
        # Reading a task is free and safe to repeat, so ride out network blips and 429 / 5xx here.
        try:
            r = requests.get(f"{BASE}/v1/videos/{task_id}", headers=HEADERS, timeout=30)
        except requests.RequestException as e:
            print("retrying:", e)
        else:
            if r.status_code != 429 and r.status_code < 500:
                task = check(r).json()
                print(task["status"], task.get("progress", ""))
                if task["status"] == "completed":
                    return
                if task["status"] == "failed":
                    raise SystemExit(f"failed: {task['error']['message']}")
        time.sleep(8)


def download(task_id, path):
    with requests.get(f"{BASE}/v1/videos/{task_id}/content", headers=HEADERS, stream=True, timeout=300) as r:
        check(r)
        with open(path, "wb") as f:
            for chunk in r.iter_content(1 << 20):
                f.write(chunk)
    print("saved", path)


p = argparse.ArgumentParser()
p.add_argument("prompt", nargs="?")
p.add_argument("--model", default="seedance-2.6-flash")
p.add_argument("--seconds", type=int, default=5)
p.add_argument("--resolution", default="720p")
p.add_argument("--ratio", default="16:9")
p.add_argument("--first", help="URL of the first frame")
p.add_argument("--last", help="URL of the last frame (needs --first)")
p.add_argument("--ref-image", action="append", help="URL of a reference image, can be repeated")
p.add_argument("--task", help="existing task ID: skip submitting, just wait and download")
p.add_argument("--out", default="video.mp4")
a = p.parse_args()

if not a.task:
    if not a.prompt:
        p.error("give a prompt, or --task")
    if a.last and not a.first:
        p.error("--last needs --first")
    if a.first and a.ref_image:
        p.error("first/last frames cannot be combined with reference images")
    body = {"model": a.model, "prompt": a.prompt, "seconds": a.seconds, "resolution": a.resolution, "aspect_ratio": a.ratio}
    if a.first:
        body["input_reference"] = a.first
    if a.last:
        body["last_frame"] = a.last
    if a.ref_image:
        body["reference_image_urls"] = a.ref_image
    a.task = submit(body)["id"]
    print("task id:", a.task)

wait(a.task)
download(a.task, a.out)
