# Inside My GPU

A miniature maintenance crew finishes rendering one image. Then someone changes the batch size to 100.

[![Three frames from the film showing a quiet shift, the cooling fan at full speed and the supervisor’s reaction](docs/preview.jpg)](video/Inside_the_GPU_Final.mp4)

**[Watch the 35-second film](video/Inside_the_GPU_Final.mp4)** · [Rebuild the edit](#rebuild-the-edit) · [Run a scene in ComfyUI](docs/comfyui.md) · [View the timings](benchmarks/timings.csv)

I made this short with FLUX 3 Image Klein and LTX-2.5 on a single GPUHub RTX PRO 6000 Blackwell. The whole story stays inside the GPU. A mouse click, a warning beacon and the crew’s reactions tell us what the person at the keyboard is doing.

## How the shots connect

Each five-second generation produced **121 frames at 24 fps**. I saved frame 120 as the starting image for the next shot. The edit plays frames 0–119 of each take, so the shared moment appears once. Seven shots give us 840 frames.

The most useful surprise came in [scene six](prompts/scene-06.txt). I wrote “Are you kidding me?” as a direction for the supervisor’s expression and asked for no speech. He said it out loud. I kept the line, gave it its own caption and let the fan drown everything out in the next shot.

| Start | Original take | Text | ComfyUI | Execution |
| --- | --- | --- | --- | ---: |
| 00:00 | [A quiet shift](clips/scene-01.mp4) | [Prompt](prompts/scene-01.txt) | [Workflow](workflows/scene-01.json) | 33.92 s |
| 00:05 | [Someone clicks Generate](clips/scene-02.mp4) | [Prompt](prompts/scene-02.txt) | [Workflow](workflows/scene-02.json) | 22.33 s |
| 00:10 | [Full load](clips/scene-03.mp4) | [Prompt](prompts/scene-03.txt) | [Workflow](workflows/scene-03.json) | 22.48 s |
| 00:15 | [The fan slows](clips/scene-04.mp4) | [Prompt](prompts/scene-04.txt) | [Workflow](workflows/scene-04.json) | 21.82 s |
| 00:20 | [A moment of relief](clips/scene-05.mp4) | [Prompt](prompts/scene-05.txt) | [Workflow](workflows/scene-05.json) | 20.97 s |
| 00:25 | [The batch size changes](clips/scene-06.mp4) | [Prompt](prompts/scene-06.txt) | [Workflow](workflows/scene-06.json) | 21.10 s |
| 00:30 | [Image 1 of 100](clips/scene-07.mp4) | [Prompt](prompts/scene-07.txt) | [Workflow](workflows/scene-07.json) | 22.36 s |

ComfyUI reported **164.98 seconds** for the seven selected video runs. That excludes the first still, downloads, setup, discarded takes and editing. The batch size and utilization captions are part of the story. They do not report telemetry from these runs.

## Rebuild the edit

Use Python 3.9+ and an FFmpeg build with FFprobe, libx264, AAC and libass. Install Inter Bold for matching captions. The included clips make this step CPU-only, with no Python packages, model downloads or API keys required.

From the project root, run the following commands. On Windows you can replace `python` with `py`.

```sh
python edit/verify.py
python edit/render.py
python edit/verify.py build/Inside_the_GPU.mp4
```

The output is `build/Inside_the_GPU.mp4`, a 1280 × 704 H.264 video with AAC audio. The renderer protects existing files. Choose another filename to try a new edit.

```sh
python edit/render.py --clean --output build/without-captions.mp4
```

Change the [caption text and timing](edit/final.ass) or adjust the [audio gain per shot](benchmarks/timings.csv). The checker validates input names, prompt consistency, stream formats, frame counts and final duration. Different fonts and FFmpeg builds can change the encoded result.

## Credits and scope

Created by Salman Khan using GPUHub compute. [ComfyUI](https://github.com/Comfy-Org/ComfyUI) provided the image-to-video template. The [generation notes](docs/comfyui.md) list model sources, environment versions and limitations. [FFmpeg](https://ffmpeg.org/) handles the edit.

This repository contains the film, its seven source takes and generation records. Model weights, the original FLUX graph and raw GPU monitoring samples are excluded. No reuse license has been selected. Third-party materials retain their respective terms.
