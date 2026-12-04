"""
make.fun competition entry.

This script locates 'entry.png' in the same directory as this file,
validates its size and magic bytes (PNG or JPEG), and copies it to
the directory specified by the MAKEFUN_OUTPUT_DIR environment variable
(defaulting to '/output').
"""

import os
import pathlib
import shutil
import sys


# Locates 'entry.png' in the same directory as this script.
def find_source():
    current_dir = pathlib.Path(__file__).parent.resolve()
    source_path = current_dir / "entry.png"
    if not source_path.exists():
        raise FileNotFoundError(f"Required file 'entry.png' not found at: {source_path}")
    return source_path


# Validates that the file is within size limits and is a valid PNG or JPEG.
def validate_image(source_path):
    # Check file size (max 1,048,576 bytes)
    file_size = source_path.stat().st_size
    if file_size > 1048576:
        raise ValueError(f"File too large: {file_size} bytes (max 1048576)")

    # Check magic bytes (PNG or JPEG)
    # PNG: 89 50 4E 47 0D 0A 1A 0A
    # JPEG: FF D8
    with open(source_path, "rb") as f:
        magic_bytes = f.read(8)

    is_png = magic_bytes.startswith(b"\x89PNG\r\n\x1a\n")
    is_jpeg = magic_bytes.startswith(b"\xff\xd8")

    if not (is_png or is_jpeg):
        raise ValueError("Invalid file format: Must be a PNG or JPEG file.")


# Copies the validated source file to the specified output directory.
def copy_entry(source_path):
    output_dir_str = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_dir = pathlib.Path(output_dir_str)
    
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except PermissionError:
        # Fallback for environments where /output might not be writable
        # and we are defaulting to it.
        print(f"Error: Cannot create or access output directory: {output_dir}", file=sys.stderr)
        sys.exit(1)

    destination_path = output_dir / "entry.png"
    shutil.copy2(source_path, destination_path)
    print(f"Successfully copied {source_path.name} to {destination_path}")


def main():
    source_path = find_source()
    validate_image(source_path)
    copy_entry(source_path)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
