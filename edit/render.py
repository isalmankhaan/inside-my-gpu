"""Assemble the seven ComfyUI takes with their original audio."""
import argparse
import csv
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = ROOT / "build" / "Inside_the_GPU.mp4"


def caption_filter():
    """Shade the lower edge gradually so text remains legible over the PCB."""
    bands = [
        f"drawbox=x=0:y={490 + i * 3}:w=iw:h=3:"
        f"c=black@{0.64 * min(1, i / 43) ** 1.6:.4f}:t=fill"
        for i in range(72)
    ]
    return ",".join(bands + ["ass=final.ass"])


def command(output, clean):
    with (ROOT / "benchmarks/timings.csv").open(newline="", encoding="utf-8") as stream:
        shots = list(csv.DictReader(stream))
    if len(shots) != 7:
        raise ValueError("Expected seven entries in benchmarks/timings.csv")

    inputs, filters, pairs = [], [], []
    for i, shot in enumerate(shots):
        clip = ROOT / "clips" / (shot["scene"] + ".mp4")
        if not clip.is_file():
            raise FileNotFoundError(clip)
        inputs.extend(["-i", str(clip)])
        # Reserve frame 120 for the handoff. Each shot plays frames 0 through 119.
        filters.append(f"[{i}:v]trim=end_frame=120,setpts=PTS-STARTPTS[v{i}]")
        filters.append(
            f"[{i}:a]atrim=end=5,asetpts=PTS-STARTPTS,volume={int(shot['gain_db'])}dB,"
            f"afade=t=in:d=0.006,afade=t=out:st=4.985:d=0.015[a{i}]"
        )
        pairs.append(f"[v{i}][a{i}]")

    filters.append("".join(pairs) + f"concat=n={len(shots)}:v=1:a=1[raw][a]")
    overlay = "null" if clean else caption_filter()
    filters.append(f"[raw]{overlay}[v]")
    return [
        "ffmpeg", "-n", "-v", "error", *inputs,
        "-filter_complex", ";".join(filters), "-map", "[v]", "-map", "[a]",
        "-map_metadata", "-1", "-r", "24", "-c:v", "libx264", "-crf", "16",
        "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart", str(output),
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--clean", action="store_true", help="Omit captions and shading")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    output = args.output.resolve()
    if not shutil.which("ffmpeg"):
        parser.error("Install FFmpeg and add it to PATH.")
    if output.exists():
        parser.error(f"{output} already exists. Choose another --output path.")
    output.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(command(output, args.clean), cwd=ROOT / "edit", check=True)
    print(output)


if __name__ == "__main__":
    main()
