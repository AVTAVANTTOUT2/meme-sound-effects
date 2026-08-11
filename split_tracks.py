#!/usr/bin/env python3
"""Split the meme sound effects compilation into individual tracks.

Uses the YouTube chapters data (34 tracks) plus 4 extra entries from the
video description that fall between chapter boundaries: boo-womp, heheheha,
wet fart, and yeet. Total: 38 individual sound effect files.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Final

INPUT_FILE: Final[str] = "full_compilation.mp3"
OUTPUT_DIR: Final[str] = "tracks"
METADATA_FILE: Final[str] = "tracks_metadata.json"

# Combined track list: YouTube description timestamps (38 entries).
# End time = next track's start time, or total duration for the last.
# Timestamps in seconds.
TRACKS: Final[list[dict[str, object]]] = [
    {"num": 1,  "start": 0,   "title": "ah fade"},
    {"num": 2,  "start": 2,   "title": "alarm"},
    {"num": 3,  "start": 9,   "title": "bad to the bone"},
    {"num": 4,  "start": 14,  "title": "bass drop"},
    {"num": 5,  "start": 18,  "title": "Ben Salisbury & Geoff Barrow - The Alien"},
    {"num": 6,  "start": 24,  "title": "boo-womp"},
    {"num": 7,  "start": 25,  "title": "boy what the hell boy"},
    {"num": 8,  "start": 28,  "title": "brain fart"},
    {"num": 9,  "start": 30,  "title": "creepy piano"},
    {"num": 10, "start": 34,  "title": "edp bell"},
    {"num": 11, "start": 42,  "title": "eh eh ehh"},
    {"num": 12, "start": 50,  "title": "fart with reverb"},
    {"num": 13, "start": 54,  "title": "flightreacts dolphin laugh"},
    {"num": 14, "start": 57,  "title": "flightreacts screaming"},
    {"num": 15, "start": 60,  "title": "gah dayum"},
    {"num": 16, "start": 62,  "title": "goku ultra instinct"},
    {"num": 17, "start": 73,  "title": "heheheha"},
    {"num": 18, "start": 74,  "title": "keemstar screaming"},
    {"num": 19, "start": 80,  "title": "legalize nuclear bombs"},
    {"num": 20, "start": 88,  "title": "metal pipe falling"},
    {"num": 21, "start": 91,  "title": "nah nah nahnah now"},
    {"num": 22, "start": 97,  "title": "nerd emoji"},
    {"num": 23, "start": 99,  "title": "omg bruh oh hell nah man wtf man"},
    {"num": 24, "start": 110, "title": "piano riff"},
    {"num": 25, "start": 112, "title": "prowler"},
    {"num": 26, "start": 116, "title": "quandale dingle wassup"},
    {"num": 27, "start": 119, "title": "random beeping noises"},
    {"num": 28, "start": 123, "title": "RHAARW"},
    {"num": 29, "start": 126, "title": "spongebob disappointed"},
    {"num": 30, "start": 129, "title": "spongebob disgusting"},
    {"num": 31, "start": 132, "title": "suspend"},
    {"num": 32, "start": 136, "title": "vine boom"},
    {"num": 33, "start": 140, "title": "wet fart"},
    {"num": 34, "start": 141, "title": "what the hell oh ma gawd"},
    {"num": 35, "start": 150, "title": "WOOOOO YEAH BABY"},
    {"num": 36, "start": 157, "title": "yeet"},
    {"num": 37, "start": 158, "title": "zelda majoras mask bell sound"},
    {"num": 38, "start": 164, "title": "__END__"},
]

# The last entry is a sentinel for end-time calculation; drop it.
REAL_TRACKS = TRACKS[:-1]
TOTAL_DURATION: Final[float] = float(TRACKS[-1]["start"])


def _sanitize_filename(title: str) -> str:
    """Replace characters unsafe for filenames with safe alternatives."""
    safe = title.strip()
    safe = safe.replace("&", "and")
    safe = re.sub(r"[^\w\s().,!'-]", "", safe)
    safe = re.sub(r"\s+", "_", safe)
    safe = safe.strip("_")
    return safe[:120]  # prevent path-too-long on some filesystems


def _compute_end_times() -> list[dict[str, object]]:
    """Compute end_time for each track based on the next track's start."""
    result: list[dict[str, object]] = []
    for i, track in enumerate(REAL_TRACKS):
        start_s = float(track["start"])
        if i + 1 < len(TRACKS):
            end_s = float(TRACKS[i + 1]["start"])
        else:
            end_s = TOTAL_DURATION
        result.append({
            "num": track["num"],
            "title": track["title"],
            "start": start_s,
            "end": end_s,
            "duration": round(end_s - start_s, 3),
        })
    return result


def _format_time(seconds: float) -> str:
    """Format seconds as HH:MM:SS.mmm for ffmpeg."""
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = seconds % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}"


def _run_ffmpeg(input_path: Path, output_path: Path, start_s: float, duration_s: float) -> None:
    """Extract a segment from the input audio file using ffmpeg."""
    cmd = [
        "ffmpeg",
        "-y",  # overwrite without asking
        "-loglevel", "error",
        "-ss", _format_time(start_s),
        "-i", str(input_path),
        "-t", _format_time(duration_s),
        "-acodec", "copy",  # no re-encode, fast
        str(output_path),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        # Fallback: re-encode if stream copy fails (e.g misaligned keyframes)
        cmd_fallback = [
            "ffmpeg",
            "-y",
            "-loglevel", "error",
            "-ss", _format_time(start_s),
            "-i", str(input_path),
            "-t", _format_time(duration_s),
            "-b:a", "320k",
            str(output_path),
        ]
        subprocess.run(cmd_fallback, check=True, capture_output=True)


def main() -> None:
    input_path = Path(INPUT_FILE)
    if not input_path.exists():
        print(f"ERROR: Input file '{INPUT_FILE}' not found. Run download first.", file=sys.stderr)
        sys.exit(1)

    output_dir = Path(OUTPUT_DIR)
    output_dir.mkdir(exist_ok=True)

    tracks = _compute_end_times()
    print(f"Total tracks to extract: {len(tracks)}")
    print(f"Source duration: {TOTAL_DURATION}s ({TOTAL_DURATION/60:.1f}min)\n")

    for track in tracks:
        num: int = int(track["num"])
        title: str = str(track["title"])
        start_s: float = float(track["start"])
        end_s: float = float(track["end"])
        duration_s: float = float(track["duration"])
        safe_name: str = _sanitize_filename(title)

        # Zero-padded track number for correct alphabetical ordering
        filename = f"{num:02d}_{safe_name}.mp3"
        output_path = output_dir / filename

        print(f"[{num:02d}/38] {title:<45s} "
              f"{_format_time(start_s)} → {_format_time(end_s)} "
              f"({duration_s:.1f}s)", end="")

        _run_ffmpeg(input_path, output_path, start_s, duration_s)

        # Verify output
        if output_path.exists() and output_path.stat().st_size > 0:
            size_kb = output_path.stat().st_size / 1024
            print(f"  ✓ {size_kb:.1f} KB")
        else:
            print(f"  ✗ FAILED")
            print(f"ERROR: Failed to extract track {num}: {title}", file=sys.stderr)
            sys.exit(1)

    # Write metadata JSON
    metadata_path = Path(METADATA_FILE)
    metadata: dict[str, object] = {
        "source": "https://youtu.be/nQstIbfauyo",
        "source_title": "Modern Meme Sound Effects Compilation",
        "total_duration_s": TOTAL_DURATION,
        "total_tracks": len(tracks),
        "tracks": tracks,
    }
    metadata_path.write_text(json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nMetadata written to {METADATA_FILE}")
    print(f"All {len(tracks)} tracks extracted successfully to '{OUTPUT_DIR}/'")


if __name__ == "__main__":
    main()
