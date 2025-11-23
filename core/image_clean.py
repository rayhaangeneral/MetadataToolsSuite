"""Image metadata stripping using Pillow and exiftool."""

import shutil
import subprocess
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    Image = None

from .utils import is_executable_available


def strip_image_pillow(path: Path, out_path: Path) -> bool:
    """Strip metadata using Pillow by re-saving the image without info/exif.
    Returns True on success.
    """
    if Image is None:
        raise RuntimeError('Pillow is not installed. Run `pip install pillow`.')

    try:
        with Image.open(path) as im:
            # Convert to a format that preserves modes and avoid keeping info/exif
            data = list(im.getdata())
            mode = im.mode
            size = im.size

            # For formats that support exif, drop exif and info.
            fmt = im.format if im.format else path.suffix.lstrip('.')

            # Special handling for different formats
            if fmt.upper() == 'JPEG' or path.suffix.lower() in ('.jpg', '.jpeg'):
                im2 = Image.new(mode, size)
                im2.putdata(data)
                im2.save(out_path, format='JPEG', quality=95, subsampling=0)
            elif fmt.upper() == 'PNG' or path.suffix.lower() == '.png':
                im2 = Image.new(mode, size)
                im2.putdata(data)
                im2.save(out_path, format='PNG')
            elif fmt.upper() == 'WEBP' or path.suffix.lower() == '.webp':
                im2 = Image.new(mode, size)
                im2.putdata(data)
                im2.save(out_path, format='WEBP', quality=95)
            elif fmt.upper() in ('TIFF', 'TIF'):
                im2 = Image.new(mode, size)
                im2.putdata(data)
                im2.save(out_path, format='TIFF')
            else:
                # Generic fallback: save as PNG
                im2 = Image.new(mode, size)
                im2.putdata(data)
                out_path = out_path.with_suffix('.png')
                im2.save(out_path, format='PNG')

        return True
    except Exception as e:
        print(f"[!] Pillow failed to strip image {path}: {e}")
        return False


def strip_image_exiftool(path: Path, out_path: Path) -> bool:
    """Use exiftool -all= -overwrite_original to remove metadata.
    """
    if not is_executable_available('exiftool'):
        return False

    try:
        tmp = out_path
        shutil.copy2(path, tmp)
        cmd = ['exiftool', '-all=', '-overwrite_original', str(tmp)]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    except subprocess.CalledProcessError as e:
        print(f"[!] exiftool failed for {path}: {e}")
        return False
