# pip install requests
import os, time, requests

BASE = "https://ysc666.xyz"
HEADERS = {"Authorization": f"Bearer {os.environ['YSCROUTER_API_KEY']}"}

def check(r):
    if not r.ok:
        raise SystemExit(f"{r.status_code}: {r.text}")
    return r

task = check(requests.post(f"{BASE}/v1/videos", headers=HEADERS, timeout=60, json={
    "model": "seedance-2.5",
    "prompt": "A paper boat drifting down a rainy street, cinematic",
    "seconds": 5,
    "resolution": "720p",
})).json()
print("task id:", task["id"])

while task["status"] not in ("completed", "failed"):
    time.sleep(8)
    task = check(requests.get(f"{BASE}/v1/videos/{task['id']}", headers=HEADERS, timeout=30)).json()
    print(task["status"], task["progress"])

if task["status"] == "failed":
    raise SystemExit(task["error"]["message"])

with requests.get(f"{BASE}/v1/videos/{task['id']}/content", headers=HEADERS, stream=True, timeout=300) as r:
    check(r)
    with open("video.mp4", "wb") as f:
        for chunk in r.iter_content(1 << 20):
            f.write(chunk)
print("saved video.mp4")
