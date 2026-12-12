#!/usr/bin/env python3
r"""Batch-transcribe all unprocessed MP4 videos in D:\BlenderVids using a single loaded CUDA WhisperModel."""

import argparse
import json
import sys
import time
import wave
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from extract_and_transcribe import (
    extract_audio,
    format_hms,
    probe_video,
    register_cuda_dll_dirs,
)


def is_already_transcribed(out_dir: Path) -> bool:
    """Return True if metadata.json and transcript.txt both exist and are non-empty."""
    meta = out_dir / "metadata.json"
    txt = out_dir / "transcript.txt"
    return (
        meta.is_file()
        and meta.stat().st_size > 0
        and txt.is_file()
        and txt.stat().st_size > 0
    )


def load_pcm_float32(audio_path: Path):
    """Load 16 kHz mono 16-bit PCM WAV as a float32 numpy array."""
    import numpy as np

    with wave.open(str(audio_path), "rb") as wf:
        if wf.getnchannels() != 1 or wf.getframerate() != 16000 or wf.getsampwidth() != 2:
            raise RuntimeError(
                f"Expected 16 kHz mono 16-bit WAV in {audio_path}, got channels={wf.getnchannels()}, "
                f"rate={wf.getframerate()}, sampwidth={wf.getsampwidth()}"
            )
        pcm_bytes = wf.readframes(wf.getnframes())
    return np.frombuffer(pcm_bytes, dtype=np.int16).astype(np.float32) / 32768.0


def main() -> int:
    parser = argparse.ArgumentParser(description="Batch-transcribe unprocessed MP4 videos on CUDA.")
    parser.add_argument("--videos-dir", default=r"D:\BlenderVids", help="Directory containing .mp4 files.")
    parser.add_argument("--output-root", default=r"D:\BlenderVids\guides", help="Root guides directory.")
    parser.add_argument("--language", default="de", help="Spoken language code (default: de).")
    parser.add_argument("--model", default="large-v3-turbo", help="Whisper model name (default: large-v3-turbo).")
    parser.add_argument("--compute-type", default="int8_float16", help="CTranslate2 compute type (default: int8_float16).")
    parser.add_argument("--device", default="cuda", help="Inference device (default: cuda).")
    parser.add_argument("--force", action="store_true", help="Re-transcribe even if outputs already exist.")
    args = parser.parse_args()

    videos_dir = Path(args.videos_dir)
    output_root = Path(args.output_root)
    output_root.mkdir(parents=True, exist_ok=True)

    videos = sorted(videos_dir.glob("*.mp4"), key=lambda p: p.name.lower())
    if not videos:
        print(f"ERROR: No .mp4 files found in {videos_dir}", file=sys.stderr)
        return 1

    pending: list[tuple[Path, Path]] = []
    for video_path in videos:
        out_dir = output_root / video_path.stem.replace(" ", "_")
        if not args.force and is_already_transcribed(out_dir):
            print(f"[skip] Already transcribed: {video_path.name} -> {out_dir.name}", flush=True)
        else:
            pending.append((video_path, out_dir))

    if not pending:
        print("[done] All videos are already transcribed.", flush=True)
        return 0

    dll_dirs = register_cuda_dll_dirs()
    print(f"[cuda] Registered DLL dirs: {dll_dirs}", flush=True)

    import imageio_ffmpeg
    from faster_whisper import WhisperModel

    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    print(
        f"[whisper] Loading model '{args.model}' once on device='{args.device}' ({args.compute_type}) "
        f"for {len(pending)} pending videos ...",
        flush=True,
    )
    model = WhisperModel(args.model, device=args.device, compute_type=args.compute_type)

    summary_rows: list[dict] = []
    batch_start = time.monotonic()

    for idx, (video_path, out_dir) in enumerate(pending, start=1):
        out_dir.mkdir(parents=True, exist_ok=True)
        print(f"\n[BATCH {idx}/{len(pending)}] {video_path.name} -> {out_dir}", flush=True)

        video_info = probe_video(ffmpeg_exe, video_path)
        print(
            f"[BATCH {idx}/{len(pending)}] Duration={video_info['duration_hms']} ({video_info['duration_seconds']}s), "
            f"Resolution={video_info['resolution']}",
            flush=True,
        )

        audio_path = out_dir / "audio.wav"
        extract_audio(ffmpeg_exe, video_path, audio_path, force=args.force)
        audio_array = load_pcm_float32(audio_path)

        t_start = time.monotonic()
        segments_iter, info = model.transcribe(
            audio_array,
            language=args.language,
            vad_filter=True,
            beam_size=5,
        )

        transcript_entries: list[dict] = []
        txt_lines: list[str] = []
        next_progress_sec = 600.0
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
                    f"[BATCH {idx}/{len(pending)}] Progress: {format_hms(seg.end)}{pct} | "
                    f"segments={len(transcript_entries)} | elapsed={time.monotonic() - t_start:.1f}s",
                    flush=True,
                )
                while next_progress_sec <= seg.end:
                    next_progress_sec += 600.0

        elapsed = time.monotonic() - t_start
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

        print(
            f"[BATCH {idx}/{len(pending)}] Done: {len(transcript_entries)} segments in {elapsed:.1f}s",
            flush=True,
        )
        summary_rows.append(
            {
                "filename": video_path.name,
                "duration": video_info["duration_hms"],
                "segments": len(transcript_entries),
                "elapsed_s": round(elapsed, 1),
            }
        )

    print("\n=== BATCH SUMMARY ===", flush=True)
    for row in summary_rows:
        print(
            f"- {row['filename']} | duration={row['duration']} | segments={row['segments']} | elapsed={row['elapsed_s']}s",
            flush=True,
        )
    print(f"Total batch elapsed: {time.monotonic() - batch_start:.1f}s", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
