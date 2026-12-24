# pip install openai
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
