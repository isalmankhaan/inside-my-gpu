"""Check shot mappings, source media, final export and optional local rebuild."""
import csv
import json
import subprocess
import sys
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check(condition, message):
    if not condition:
        raise SystemExit(message)


def media(path, frames):
    raw = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-of", "json", str(path)
    ])
    streams = {s["codec_type"]: s for s in json.loads(raw)["streams"]}
    video = streams["video"]
    check((video["width"], video["height"], video["r_frame_rate"]) ==
          (1280, 704, "24/1"), f"Unexpected geometry or fps in {path}")
    check(int(video["nb_frames"]) == frames, f"Unexpected frame count in {path}")
    check(video["codec_name"] == "h264" and streams["audio"]["codec_name"] == "aac",
          f"Expected H.264 and AAC in {path}")
    if frames == 840:
        for kind in ("audio", "video"):
            check(abs(float(streams[kind]["duration"]) - 35) < 0.025,
                  f"Unexpected {kind} duration in {path}")


def main():
    with (ROOT / "benchmarks/timings.csv").open(encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    check(len(rows) == 7, "Expected seven shots")
    for index, row in enumerate(rows, 1):
        name = row["scene"]
        check(name == f"scene-{index:02}", f"Unexpected scene order at {name}")
        image = row["input"]
        check((ROOT / "input" / image).is_file(), f"Missing {image}")
        prompt = (ROOT / "prompts" / f"{name}.txt").read_text(encoding="utf-8").strip()
        graph = json.loads((ROOT / "api" / f"{name}.json").read_bytes())
        workflow = json.loads((ROOT / "workflows" / f"{name}.json").read_bytes())
        widgets = [v for n in workflow["nodes"] for v in n.get("widgets_values", [])]
        values = [v for node in graph.values() for v in node["inputs"].values()]
        for fields in (widgets, values):
            check(image in fields and any(str(v).strip() == prompt for v in fields),
                  f"Check the input and prompt for {name}")
        media(ROOT / "clips" / f"{name}.mp4", 121)
    media(ROOT / "video/Inside_the_GPU_Final.mp4", 840)
    for path in sys.argv[1:]:
        media(Path(path), 840)
    total = sum(Decimal(row["execution_seconds"]) for row in rows)
    print(f"Verified {len(rows)} scenes and 35-second export. Selected runs took {total} s.")


if __name__ == "__main__":
    main()
