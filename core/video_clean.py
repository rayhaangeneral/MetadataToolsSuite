"""Video metadata stripping using ffmpeg."""

import subprocess
from pathlib import Path

from .utils import is_executable_available


def strip_video_ffmpeg(path: Path, out_path: Path) -> bool:
    """Use ffmpeg to remux the file and drop all metadata.
    Removes container metadata and codec info.
    """
    if not is_executable_available('ffmpeg'):
        print('[!] ffmpeg is required to strip video metadata but is not installed or not on PATH.')
        return False

    try:
        # First attempt: Use -movflags use_metadata_tags and -map_metadata -1 to strip all metadata
        cmd = [
            'ffmpeg', '-y', '-i', str(path),
            '-map', '0',
            '-map_metadata', '-1',
            '-map_chapters', '-1',
            '-c', 'copy',
            '-metadata', 'title=',
            '-metadata', 'artist=',
            '-metadata', 'album=',
            '-metadata', 'date=',
            '-metadata', 'comment=',
            str(out_path)
        ]
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if proc.returncode == 0:
            return True
        
        # Fallback: Re-encode with minimal settings to strip all metadata
        print(f"[i] ffmpeg copy failed for {path}. Attempting re-encode to strip metadata.")
        cmd2 = [
            'ffmpeg', '-y', '-i', str(path),
            '-map_metadata', '-1',
            '-map_chapters', '-1',
            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
            '-c:a', 'aac', '-b:a', '192k',
            str(out_path)
        ]
        proc2 = subprocess.run(cmd2, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if proc2.returncode == 0:
            return True
        
        print(f"[!] ffmpeg failed to strip metadata for {path}: {proc2.stderr.decode(errors='ignore')}")
        return False
    except Exception as e:
        print(f"[!] ffmpeg exception for {path}: {e}")
        return False
