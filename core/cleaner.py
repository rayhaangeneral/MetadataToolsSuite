"""Main cleaner module - orchestrates metadata removal."""

import os
import shutil
from pathlib import Path
from typing import List, Tuple

from .image_clean import strip_image_pillow, strip_image_exiftool
from .video_clean import strip_video_ffmpeg
from .utils import is_executable_available, backup_file


IMAGE_EXTS = {'.jpg', '.jpeg', '.png', '.webp', '.tiff', '.tif', '.bmp'}
VIDEO_EXTS = {'.mp4', '.mov', '.mkv', '.webm', '.avi', '.m4v'}
SUPPORTED_EXTS = IMAGE_EXTS.union(VIDEO_EXTS)


def process_file(path: Path, args=None) -> Tuple[bool, str]:
    """Process a single file. Returns (success, message)."""
    suffix = path.suffix.lower()
    out_path = path.with_name(path.stem + '_nometa' + path.suffix)

    # Handle default args
    backup = getattr(args, 'backup', False) if args else False
    use_exiftool = getattr(args, 'use_exiftool', False) if args else False

    try:
        if suffix in IMAGE_EXTS:
            # Use Pillow first
            ok = strip_image_pillow(path, out_path)
            if not ok:
                return False, 'Pillow failed'

            # Optionally run exiftool to be thorough
            if use_exiftool and is_executable_available('exiftool'):
                ok2 = strip_image_exiftool(out_path, out_path)
                if not ok2:
                    return False, 'exiftool failed'

            # Move output into place
            if backup:
                backup_file(path)
            shutil.move(str(out_path), str(path))
            return True, 'Stripped image metadata'

        elif suffix in VIDEO_EXTS:
            ok = strip_video_ffmpeg(path, out_path)
            if not ok:
                return False, 'ffmpeg failed'
            if backup:
                backup_file(path)
            shutil.move(str(out_path), str(path))
            return True, 'Stripped video metadata'
        else:
            return False, 'Unsupported file type'
    except Exception as e:
        return False, f'Exception: {e}'


def gather_files(input_path: Path, recursive: bool) -> List[Path]:
    """Gather all supported image/video files from input path."""
    files = []
    if input_path.is_file():
        files.append(input_path)
        return files

    if recursive:
        for root, dirs, filenames in os.walk(input_path):
            for fn in filenames:
                p = Path(root) / fn
                if p.suffix.lower() in SUPPORTED_EXTS:
                    files.append(p)
    else:
        for child in input_path.iterdir():
            if child.is_file() and child.suffix.lower() in SUPPORTED_EXTS:
                files.append(child)
    return files
