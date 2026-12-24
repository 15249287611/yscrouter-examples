import { writeFile } from "node:fs/promises";

const BASE = "https://ysc666.xyz";
const headers = {
  Authorization: `Bearer ${process.env.YSCROUTER_API_KEY}`,
  "Content-Type": "application/json",
};

async function call(path, init = {}) {
  const res = await fetch(BASE + path, { ...init, headers });
  if (!res.ok) throw new Error(`${res.status}: ${await res.text()}`);
  return res;
}

let task = await (await call("/v1/videos", {
  method: "POST",
  body: JSON.stringify({
    model: "seedance-2.5",
    prompt: "A paper boat drifting down a rainy street, cinematic",
    seconds: 5,
    resolution: "720p",
  }),
})).json();

while (!["completed", "failed"].includes(task.status)) {
  await new Promise((resolve) => setTimeout(resolve, 8000));
  task = await (await call(`/v1/videos/${task.id}`)).json();
  console.log(task.status, task.progress);
}

if (task.status === "failed") throw new Error(task.error.message);
const video = await call(`/v1/videos/${task.id}/content`);
await writeFile("video.mp4", Buffer.from(await video.arrayBuffer()));
