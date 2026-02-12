"""
Image to WebP Converter
Converts PNG, JPG, JPEG, BMP, TIFF, and GIF images to WebP format.
HEIC/HEIF files are skipped (convert those manually).

Usage:
    python3 convert_to_webp.py <path>           # Convert single file or all images in folder
    python3 convert_to_webp.py <path> -q 80     # Set quality (1-100, default: 80)
    python3 convert_to_webp.py <path> -r        # Recursive (include subfolders)
    python3 convert_to_webp.py <path> --delete   # Delete originals after conversion

Requirements (Ubuntu):
    sudo apt install python3-pil
"""

import argparse
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("Pillow is required. Install it with: sudo apt install python3-pil")
    sys.exit(1)

SUPPORTED = {".png", ".jpg", ".jpeg", ".bmp", ".tiff", ".tif", ".gif"}
HEIC_EXTS = {".heic", ".heif"}


def convert_image(filepath: Path, quality: int, delete_original: bool) -> bool:
    output = filepath.with_suffix(".webp")
    try:
        with Image.open(filepath) as img:
            img.save(output, "WEBP", quality=quality)

        old_size = filepath.stat().st_size / 1024
        new_size = output.stat().st_size / 1024
        reduction = ((old_size - new_size) / old_size) * 100 if old_size > 0 else 0

        print(f"  ✓ {filepath.name} → {output.name}  ({old_size:.1f}KB → {new_size:.1f}KB, -{reduction:.1f}%)")

        if delete_original:
            filepath.unlink()

        return True
    except Exception as e:
        print(f"  ✗ {filepath.name} — {e}")
        return False


def main():
    parser = argparse.ArgumentParser(description="Convert images to WebP format")
    parser.add_argument("path", help="File or directory path")
    parser.add_argument("-q", "--quality", type=int, default=80, help="WebP quality 1-100 (default: 80)")
    parser.add_argument("-r", "--recursive", action="store_true", help="Process subfolders recursively")
    parser.add_argument("--delete", action="store_true", help="Delete original files after conversion")
    args = parser.parse_args()

    target = Path(args.path)

    if not target.exists():
        print(f"Error: '{target}' not found.")
        sys.exit(1)

    # Collect files
    if target.is_file():
        all_files = [target]
    else:
        pattern = "**/*" if args.recursive else "*"
        all_files = [f for f in target.glob(pattern) if f.is_file()]

    files = [f for f in all_files if f.suffix.lower() in SUPPORTED]
    skipped_heic = [f for f in all_files if f.suffix.lower() in HEIC_EXTS]

    if skipped_heic:
        print(f"Skipping {len(skipped_heic)} HEIC file(s) — convert manually:")
        for f in skipped_heic:
            print(f"  ⏭ {f.name}")
        print()

    if not files:
        print("No supported images found.")
        sys.exit(0)

    print(f"Converting {len(files)} image(s) to WebP (quality: {args.quality}):\n")

    success = sum(1 for f in files if convert_image(f, args.quality, args.delete))

    print(f"\nDone: {success}/{len(files)} converted successfully.")


if __name__ == "__main__":
    main()