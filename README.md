# imageToWebpConverter
For clients that want 30000 images on their website hope anyone finds this helpful

A simple Python script that batch-converts images to WebP format with size reduction reporting.

## Supported Formats

| Format | Supported |
|--------|-----------|
| PNG | ✅ |
| JPG / JPEG | ✅ |
| BMP | ✅ |
| TIFF | ✅ |
| GIF | ✅ |
| HEIC / HEIF | ❌ (skipped, listed for manual conversion) |

## Requirements

```bash
sudo apt install python3-pil
```

## Usage

```bash
# Convert all images in a folder
python3 convert_to_webp.py ./images

# Convert a single file
python3 convert_to_webp.py photo.png

# Set quality (1-100, default: 80)
python3 convert_to_webp.py ./images -q 90

# Include subfolders
python3 convert_to_webp.py ./images -r

# Delete originals after conversion
python3 convert_to_webp.py ./images --delete
```

## What It Does

- Converts supported image formats to `.webp`
- Shows file size before/after and percentage reduction for each file
- Optionally processes subfolders recursively
- Optionally deletes original files after successful conversion

## What It Doesn't Do

- **No HEIC/HEIF conversion** — these are skipped and listed in the output so you can convert them manually
- **No resizing or cropping** — images are converted as-is, dimensions stay the same
- **No overwrite protection** — if a `.webp` file with the same name already exists, it will be overwritten
- **No animated GIF support** — only the first frame is converted
- **No metadata preservation** — EXIF data (camera info, GPS, etc.) is not carried over to the WebP output
