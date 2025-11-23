"""Utility functions for metadata cleaning."""

import shutil
from pathlib import Path


def is_executable_available(name: str) -> bool:
    """Check if an executable is available on PATH."""
    return shutil.which(name) is not None


def backup_file(path: Path) -> Path:
    """Create a backup of the file with .bak extension."""
    backup_path = path.with_suffix(path.suffix + '.bak')
    counter = 0
    while backup_path.exists():
        counter += 1
        backup_path = path.with_suffix(path.suffix + f'.bak{counter}')
    shutil.copy2(path, backup_path)
    return backup_path
