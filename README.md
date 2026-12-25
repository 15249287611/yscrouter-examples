# AI video API tutorial: Seedance, Wan and Nano Banana with one key

Generate your first video from Python, Node.js or cURL in about ten minutes. The same code runs 13 video models and 6 image models: you only change `model`.

The examples call [yscRouter](https://ysc666.xyz/en/), a paid third-party API platform. We run it, and this repo is ours. There is no free credit and top-ups are not refundable, so start small: the first example below costs **$0.126**, and the smallest top-up is $5.

- [1. Get a key](#1-get-a-key)
- [2. Make a video](#2-make-a-video)
- [3. Animate an image](#3-animate-an-image)
- [4. Make an image](#4-make-an-image)
- [Which model should I use?](#which-model-should-i-use)
- [Keep the cost down](#keep-the-cost-down)
- [Errors](#errors)

## 1. Get a key

1. [Sign up](https://ysc666.xyz/sign-up) and add credit in your Wallet: USDT on TRC20 ($5 minimum) or PayPal ($10 minimum, plus a 5% fee).
2. Create a key on the [API Keys](https://ysc666.xyz/keys) page.
3. Put it in an environment variable:

```bash
export YSCROUTER_API_KEY="sk-..."
```

Anyone who has the key can spend your balance. Keep it on your server, never in a web page, an app or a public repo.

## 2. Make a video

```bash
git clone https://github.com/15249287611/yscrouter-examples
cd yscrouter-examples
pip install requests
python video.py "A paper boat drifting down a rainy street, cinematic"
```

It prints a task ID, waits, and saves `video.mp4`. Most videos take a few minutes. Prefer Node.js 18+? Run `node video.mjs`.

Behind the script there are three calls. Video generation is asynchronous, so you submit a task, check on it, then download the file.

**Submit**

```bash
curl https://ysc666.xyz/v1/videos \
  -H "Authorization: Bearer $YSCROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "seedance-2.6-flash",
    "prompt": "A paper boat drifting down a rainy street, cinematic",
    "seconds": 5,
    "resolution": "720p",
    "aspect_ratio": "16:9"
  }'
```

The reply has an `id` such as `task_abc123`. Save it.

**Check** every 5–10 seconds. `status` goes from `queued` to `in_progress`, then `completed` or `failed`:

```bash
curl https://ysc666.xyz/v1/videos/task_abc123 \
  -H "Authorization: Bearer $YSCROUTER_API_KEY"
```

**Download**

```bash
curl -L https://ysc666.xyz/v1/videos/task_abc123/content \
  -H "Authorization: Bearer $YSCROUTER_API_KEY" \
  -o video.mp4
```

A completed task also returns a `url` that opens without a key for 30 days. Copy the file to your own storage before then.

## 3. Animate an image

| You want to | Send |
|---|---|
| Bring a picture to life | `input_reference`: the first frame |
| Control the start and the end | `input_reference` and `last_frame` |
| Keep a character, product or style | `reference_image_urls`: a list |

```bash
python video.py "The flower slowly opens" --first https://example.com/first.png --last https://example.com/last.png
python video.py "The robot from the reference image walks through a night market" --ref-image https://example.com/robot.png
```

Two rules catch most people out:

- Media must be public `http(s)` links. File uploads and base64 are not supported.
- First and last frames cannot be combined with reference images, videos or audio.

## 4. Make an image

The OpenAI Python SDK works as it is. Change the address and the key:

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://ysc666.xyz/v1",
    api_key=os.environ["YSCROUTER_API_KEY"],
    max_retries=0,
)
image = client.images.generate(
    model="image-2.6",
    prompt="A ginger cat reading a newspaper, watercolor",
    size="1024x1024",
)
print(image.data[0].url)
```

That is `image.py`; it costs $0.0259. `max_retries=0` matters: a request that timed out may still be running, and a retry is charged again.

For 4K, several images, or a slow model (`moss-image` takes about 3 minutes, `banana-pro` about 1.5), use the background version, so a dropped connection doesn't lose the result: `python image_async.py "A lighthouse at dawn"` ($0.0573).

## Which model should I use?

| For | Model | 5 s at 720p |
|---|---|---|
| Cheap drafts | `seedance-2.6-flash` | $0.126 |
| Very short clips, from 2 s | `wan3` | $0.146 |
| Long single shots, up to 45 s | `wan4` | $0.18 |
| 4K, or up to 30 reference images | `seedance-2.5` | $0.279 |
| The newest Seedance, up to 4K | `seedance-2.6` | $0.315 |

Prices were checked on 2026-12-25 and can change. The [price list](https://ysc666.xyz/en/model-api/) is always current and covers all 19 models.

If you only need one model at high volume, compare with the vendor's own API first. A platform like ours makes sense when you want several models without a contract for each.

## Keep the cost down

1. **Don't test prompts in 4K.** Draft at 720p and render the final version once. On `seedance-2.5`, 4K costs 4.5 times as much per second as 720p.
2. **Don't resend after a timeout.** The first task may be running, and a second one is charged again. Look in the [task logs](https://ysc666.xyz/usage-logs/task) first, then pick it up with `python video.py --task task_abc123`.
3. **Reference videos can add to the bill.** On `seedance-2.5`, `seedance-2.5-stable`, `seedance-2.6`, `seedance-2.6-flash`, `wan3-prime`, `wan4` and `wan4-prime`, the seconds of a reference video are charged too. On `wan3`, `seedance-2.5-flash` and the `seedance-2.0` family they are not.
4. **Give each project its own key and quota.** The key stops working when the quota runs out.

Failed tasks cost nothing. The price is reserved when you submit and goes back to your balance if the task fails.

## Errors

| Status | Meaning | Do this |
|---|---|---|
| 400 | Invalid parameters | Read `error.message`, fix the request |
| 401 | Missing or wrong key | The header must be `Authorization: Bearer sk-...` |
| 403 | Not enough balance or quota | Add credit, or raise the key's quota |
| 404, 503 | Wrong model name, or model unavailable | Check the name, then try later |
| 429 | Too many requests | Slow down, then retry |
| 5xx, 524 | Server or network problem | Check the task before you resend |

## Files

| File | What it does |
|---|---|
| `video.py` | Text to video, image to video, and resuming a task |
| `video.mjs` | Text to video in Node.js 18+ |
| `image.py` | An image with the OpenAI Python SDK |
| `image_async.py` | A 4K image as a background task |

More: [API reference](https://ysc666.xyz/docs/en/) · [FAQ](https://ysc666.xyz/docs/en/faq/) · [中文文档](https://ysc666.xyz/docs/zh-CN/)

Something unclear or broken? [Open an issue](https://github.com/15249287611/yscrouter-examples/issues). Leave your key out of it.

yscRouter is an independent third-party platform and is not affiliated with the model vendors. Model names and trademarks belong to their owners.
