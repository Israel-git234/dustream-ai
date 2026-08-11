from __future__ import annotations

from pathlib import Path

from moviepy import AudioFileClip, VideoFileClip, concatenate_videoclips


class AssemblyError(Exception):
    pass


def merge(video_path: Path, audio_path: Path, job_dir: Path, output_name: str = "lesson.mp4") -> Path:
    job_dir.mkdir(parents=True, exist_ok=True)
    final_path = job_dir / output_name

    audio_probe = AudioFileClip(str(audio_path))
    audio_duration = audio_probe.duration
    audio_probe.close()

    video_clip = VideoFileClip(str(video_path))
    audio_clip = AudioFileClip(str(audio_path))

    try:
        if video_clip.duration < audio_duration:
            freeze_duration = audio_duration - video_clip.duration
            last_frame = video_clip.to_ImageClip(t=max(video_clip.duration - 0.05, 0)).with_duration(
                freeze_duration
            )
            video_clip = concatenate_videoclips([video_clip, last_frame])
        elif video_clip.duration > audio_duration:
            video_clip = video_clip.subclipped(0, audio_duration)

        final = video_clip.with_audio(audio_clip)
        final.write_videofile(
            str(final_path),
            codec="libx264",
            audio_codec="aac",
            logger=None,
        )
        final.close()
    except Exception as exc:
        raise AssemblyError(f"Failed to merge audio and video: {exc}") from exc
    finally:
        video_clip.close()
        audio_clip.close()

    if not final_path.exists():
        raise AssemblyError("Merged video file was not created.")

    return final_path
