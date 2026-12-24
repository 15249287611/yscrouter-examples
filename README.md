# yscRouter examples

Code samples for [yscRouter](https://ysc666.xyz) (ysc666.xyz), a third-party platform that puts AI video and image models such as Seedance, Wan, GPT Image and Nano Banana behind one key and an OpenAI-style API.

yscRouter（ysc666.xyz）的调用示例：一个密钥、OpenAI 格式，调用 Seedance、Wan、GPT Image、Nano Banana 等视频和图片模型。

| File | What it does |
|---|---|
| `video.py` | Submit a video, wait and download it (Python, `requests`) |
| `video.mjs` | The same in Node.js 18+ |
| `image.py` | Generate an image with the OpenAI Python SDK |

```bash
export YSCROUTER_API_KEY="sk-..."   # create one at https://ysc666.xyz/keys
pip install requests openai
python video.py
```

These calls are billed to your account. Video is charged per second or per video, images per image; failed tasks are refunded.

- [Models and prices](https://ysc666.xyz/en/model-api/) · [模型与价格](https://ysc666.xyz/model-api/)
- [API guide](https://ysc666.xyz/docs/en/) · [接入文档](https://ysc666.xyz/docs/zh-CN/)

yscRouter is not affiliated with the model vendors. Model names and trademarks belong to their owners.
