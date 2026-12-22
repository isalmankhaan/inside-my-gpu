# Rerender a scene

[Back to the film](../README.md)

To change the story, start with a single shot. Scene 06 is a useful experiment because the generated speech diverged from the written direction.

## Recorded environment

| Component | Original run |
| --- | --- |
| Compute | One NVIDIA RTX PRO 6000 Blackwell Server Edition, 96 GB, on GPUHub |
| Container | Ubuntu 22.04, 120 GiB memory limit |
| Runtime | Python 3.12.3, PyTorch 2.12.1+cu130 |
| ComfyUI | 0.49.0, frontend 1.62.3, templates 0.11.142 |
| Video | LTX-2.5 22B distilled INT8, 5 seconds at 24 fps |
| Resolution selector | Widescreen 16:9, 0.90 MP, multiple of 32 |
| Edit | FFmpeg 7.1.6, Inter Bold |

## Model files

Use an existing ComfyUI installation with the LTX-2.5 image-to-video nodes. The table lists paths relative to `ComfyUI/models/`. Follow the source repositories’ access and license terms. Keep credentials out of workflows and commits.

| Folder | Filename | Source |
| --- | --- | --- |
| diffusion_models | `ltx-2.5-22b-distilled-transformer-comfy-int8-convrot.safetensors` | [Lightricks](https://huggingface.co/Lightricks/LTX-2.5) |
| text_encoders | `gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors` | [Lightricks](https://huggingface.co/Lightricks/LTX-2.5) |
| text_encoders | `gemma4_e2b_it_int8_convrot.safetensors` | [Comfy-Org](https://huggingface.co/Comfy-Org/gemma-4) |
| vae | `ltx-2.5-video-vae-bf16.safetensors` | [Lightricks](https://huggingface.co/Lightricks/LTX-2.5) |
| vae | `ltx-2.5-audio-vae-bf16.safetensors` | [Lightricks](https://huggingface.co/Lightricks/LTX-2.5) |
| latent_upscale_models | `ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors` | [Lightricks](https://huggingface.co/Lightricks/LTX-2.5) |

The smaller Gemma encoder belongs to the prompt enhancer. The recorded runs left enhancement off.

## Try scene 06

1. Copy [the starting frame](../input/Scene06_Inside_start.png) into `ComfyUI/input/`, or upload it in **Load First Frame**.
2. Open [scene-06.json](../workflows/scene-06.json) in ComfyUI. Confirm that the technician is kneeling with his eyes closed.
3. Keep the recorded model selections. Set a fresh **Save Video** prefix to keep your takes separate.
4. Run once. For a comparison, remove the quoted line from the prompt in the node and run again. Listen for speech and compare the facial reaction.

The [plain text prompts](../prompts/) are reference copies. Editing them does not change the graph. The [API graphs](../api/) are the executed prompt objects extracted from the source files. They preserve individual noise values for both sampling stages. A single fixed seed cannot guarantee identical results.

## Continue from a new take

If you change one shot, pass its final frame into the next. Run this command in the folder containing your new five-second take. Choose an unused output name.

```sh
ffmpeg -n -i take.mp4 -vf reverse -frames:v 1 -update 1 next-start.png
```

Upload the result in the next workflow. This method buffers the short clip in memory. Check that the subject, pose and lighting match before continuing.

The original opening still was generated with FLUX 3 Image Klein. The included opening PNG was converted from the available WebP copy. Later inputs are decoded final frames from the preceding source clips. The second take retains the original Scene01 save prefix in its graph. See the [filename mapping](../benchmarks/timings.csv) for the shot order.
