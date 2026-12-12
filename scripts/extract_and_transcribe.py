#!/usr/bin/env python3
"""Extract audio from a video file and transcribe it using faster-whisper on CUDA."""

import argparse
import json
import os
import re
import subprocess
import sys
import time
import wave
from pathlib import Path


def register_cuda_dll_dirs() -> list[str]:
    """Register nvidia-cublas-cu12 and nvidia-cudnn-cu12 DLL directories on Windows."""
    added: list[str] = []
    site_packages = Path(sys.prefix) / "Lib" / "site-packages"
    candidates = [
        site_packages / "nvidia" / "cublas" / "bin",
        site_packages / "nvidia" / "cudnn" / "bin",
    ]
    for dll_dir in candidates:
        if dll_dir.is_dir():
            dir_str = str(dll_dir)
            if hasattr(os, "add_dll_directory"):
                os.add_dll_directory(dir_str)
            os.environ["PATH"] = dir_str + os.pathsep + os.environ.get("PATH", "")
            added.append(dir_str)
    return added


def format_hms(seconds: float) -> str:
    """Format seconds as HH:MM:SS."""
    total_sec = max(0, int(round(seconds)))
    hours, rem = divmod(total_sec, 3600)
    minutes, secs = divmod(rem, 60)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def parse_ffmpeg_metadata(stderr_text: str) -> dict:
    """Parse duration, video resolution, and audio stream info from ffmpeg stderr."""
    duration_seconds = None
    dur_match = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", stderr_text)
    if dur_match:
        h, m, s = int(dur_match.group(1)), int(dur_match.group(2)), float(dur_match.group(3))
        duration_seconds = round(h * 3600 + m * 60 + s, 2)

    resolution = None
    for line in stderr_text.splitlines():
        if "Video:" in line:
            res_match = re.search(r"\b(\d{3,5}x\d{3,5})\b", line)
            if res_match:
                resolution = res_match.group(1)
                break

    audio_streams = [line.strip() for line in stderr_text.splitlines() if "Audio:" in line]

    return {
        "duration_seconds": duration_seconds,
        "duration_hms": format_hms(duration_seconds) if duration_seconds is not None else None,
        "resolution": resolution,
        "audio_streams": audio_streams,
    }


def probe_video(ffmpeg_exe: str, video_path: Path) -> dict:
    """Run ffmpeg -i to inspect media streams without writing any output."""
    proc = subprocess.run(
        [ffmpeg_exe, "-hide_banner", "-i", str(video_path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    info = parse_ffmpeg_metadata(proc.stderr)
    if not info["audio_streams"]:
        raise RuntimeError(
            f"No audio stream detected in '{video_path}'. ffmpeg output:\n{proc.stderr}"
        )
    return info


def extract_audio(ffmpeg_exe: str, video_path: Path, audio_path: Path, force: bool) -> None:
    """Extract 16 kHz mono PCM WAV from video_path to audio_path."""
    if audio_path.exists() and audio_path.stat().st_size > 0 and not force:
        print(f"[audio] Using existing audio file: {audio_path}", flush=True)
        return

    print(f"[audio] Extracting 16 kHz mono WAV to {audio_path} ...", flush=True)
    t0 = time.monotonic()
    cmd = [
        ffmpeg_exe,
        "-hide_banner",
        "-loglevel",
        "error",
        "-y",
        "-i",
        str(video_path),
        "-vn",
        "-ac",
        "1",
        "-ar",
        "16000",
        "-c:a",
        "pcm_s16le",
        str(audio_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg audio extraction failed (code {proc.returncode}): {proc.stderr}")
    if not audio_path.exists() or audio_path.stat().st_size == 0:
        raise RuntimeError(f"Extracted audio file is missing or empty: {audio_path}")
    print(f"[audio] Done in {time.monotonic() - t0:.1f}s ({audio_path.stat().st_size / (1024*1024):.1f} MB)", flush=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract audio and transcribe video with faster-whisper.")
    parser.add_argument("--video", required=True, help="Path to input video file.")
    parser.add_argument("--out-dir", required=True, help="Output directory for transcript and metadata.")
    parser.add_argument("--language", default="de", help="Spoken language code (default: de).")
    parser.add_argument("--model", default="large-v3-turbo", help="Whisper model name (default: large-v3-turbo).")
    parser.add_argument("--compute-type", default="int8_float16", help="CTranslate2 compute type (default: int8_float16).")
    parser.add_argument("--device", default="cuda", help="Inference device (default: cuda).")
    parser.add_argument("--force", action="store_true", help="Re-extract audio even if audio.wav already exists.")
    args = parser.parse_args()

    video_path = Path(args.video)
    if not video_path.is_file():
        print(f"ERROR: Video file not found: {video_path}", file=sys.stderr)
        return 1

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    dll_dirs = register_cuda_dll_dirs()
    print(f"[cuda] Registered DLL dirs: {dll_dirs}", flush=True)

    import imageio_ffmpeg
    import numpy as np
    from faster_whisper import WhisperModel

    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    print(f"[probe] Inspecting {video_path} ...", flush=True)
    video_info = probe_video(ffmpeg_exe, video_path)
    print(
        f"[probe] Duration={video_info['duration_hms']} ({video_info['duration_seconds']}s), "
        f"Resolution={video_info['resolution']}, Audio={video_info['audio_streams']}",
        flush=True,
    )

    audio_path = out_dir / "audio.wav"
    extract_audio(ffmpeg_exe, video_path, audio_path, force=args.force)

    print(f"[audio] Loading 16 kHz PCM samples from {audio_path} ...", flush=True)
    with wave.open(str(audio_path), "rb") as wf:
        if wf.getnchannels() != 1 or wf.getframerate() != 16000 or wf.getsampwidth() != 2:
            raise RuntimeError(
                f"Expected 16 kHz mono 16-bit WAV, got channels={wf.getnchannels()}, "
                f"rate={wf.getframerate()}, sampwidth={wf.getsampwidth()}"
            )
        pcm_bytes = wf.readframes(wf.getnframes())
    audio_array = np.frombuffer(pcm_bytes, dtype=np.int16).astype(np.float32) / 32768.0

    print(f"[whisper] Loading model '{args.model}' on device='{args.device}' ({args.compute_type}) ...", flush=True)
    model = WhisperModel(args.model, device=args.device, compute_type=args.compute_type)

    print(f"[whisper] Transcribing {audio_path} (language={args.language}, vad_filter=True, beam_size=5) ...", flush=True)
    t_start = time.monotonic()
    segments_iter, info = model.transcribe(
        audio_array,
        language=args.language,
        vad_filter=True,
        beam_size=5,
    )

    transcript_entries: list[dict] = []
    txt_lines: list[str] = []
    next_progress_sec = 300.0
    total_dur = video_info["duration_seconds"] or getattr(info, "duration", 0.0) or 0.0

    for seg in segments_iter:
        text = seg.text.strip()
        if not text:
            continue
        start_hms = format_hms(seg.start)
        transcript_entries.append(
            {
                "start": round(seg.start, 2),
                "end": round(seg.end, 2),
                "start_hms": start_hms,
                "text": text,
            }
        )
        txt_lines.append(f"[{start_hms}] {text}")

        if seg.end >= next_progress_sec:
            pct = f" ({(seg.end / total_dur) * 100:.1f}%)" if total_dur > 0 else ""
            print(
                f"[whisper] Progress: {format_hms(seg.end)}{pct} | segments={len(transcript_entries)} | elapsed={time.monotonic() - t_start:.1f}s",
                flush=True,
            )
            while next_progress_sec <= seg.end:
                next_progress_sec += 300.0

    elapsed = time.monotonic() - t_start
    print(f"[whisper] Finished {len(transcript_entries)} segments in {elapsed:.1f}s.", flush=True)

    metadata = {
        "source_path": str(video_path),
        "duration_seconds": video_info["duration_seconds"],
        "duration_hms": video_info["duration_hms"],
        "resolution": video_info["resolution"],
        "audio_streams": video_info["audio_streams"],
        "model": args.model,
        "device": args.device,
        "compute_type": args.compute_type,
        "language": args.language,
        "detected_language": getattr(info, "language", args.language),
        "language_probability": getattr(info, "language_probability", None),
        "segment_count": len(transcript_entries),
        "transcription_elapsed_seconds": round(elapsed, 2),
    }

    (out_dir / "metadata.json").write_text(json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8")
    (out_dir / "transcript.json").write_text(
        json.dumps(transcript_entries, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (out_dir / "transcript.txt").write_text("\n".join(txt_lines) + ("\n" if txt_lines else ""), encoding="utf-8")

    print(f"[done] Wrote metadata.json, transcript.json, transcript.txt to {out_dir}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
