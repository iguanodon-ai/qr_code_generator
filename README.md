# QR Code Generator with Logo Overlay

A command-line tool for generating high-resolution QR codes with custom circular logo overlays, suitable for printing on large formats such as A0 posters.

## Features

- Generate high-resolution QR codes (default 4000×4000 pixels)
- Add custom logo overlays with circular white backgrounds
- Customisable output size and file paths
- Command-line interface with sensible defaults
- High error correction for reliable scanning

## Installation

```bash
# Clone the repository
git clone https://github.com/iguanodon-ai/qr_code_generator.git
cd qr_code_generator

# Install dependencies
poetry install
```

## Usage

### Basic Usage (with defaults)

```bash
poetry run python main.py
```

This generates a QR code for `https://huggingface.co/datasets/palmaoui/AladdinBench` with `genie.png` as the logo.

### Custom URL and Logo

```bash
poetry run python main.py --url "https://your-url.com" --image "your-logo.png"
```

### Additional Options

```bash
poetry run python main.py \
  --url "https://example.com" \
  --image "logo.png" \
  --output "custom_qr.png" \
  --size 2000
```

### Short Flags

```bash
poetry run python main.py -u "https://example.com" -i "logo.png" -o "qr.png" -s 2000
```

## Options

- `--url`, `-u`: The URL to encode in the QR code (default: HuggingFace AladdinBench dataset)
- `--image`, `-i`: Path to the logo image file (default: `genie.png`)
- `--output`, `-o`: Output file path (default: `qr_code.png`)
- `--size`, `-s`: Output size in pixels (default: 4000)

## Requirements

- Python ≥3.10
- qrcode ≥8.2
- Pillow ≥12.0.0
- typer ≥0.9.0

## How It Works

1. Generates a high-resolution QR code with maximum error correction
2. Creates a circular white background overlay
3. Resizes and centres your logo within the circular background
4. Combines the logo overlay with the QR code
5. Saves the final image as a PNG file

The high error correction level (ERROR_CORRECT_H) allows up to 30% of the QR code to be covered whilst maintaining scannability.

# License and contact

<a href="https://iguanodon.ai"><img src="img/iguanodon.ai.png" width="125" height="125" align="right" /></a>

This code was written by Simon Hengchen ([https://iguanodon.ai](https://iguanodon.ai)). The code is made available to the public [under the permissive CC BY-SA 4.0 license](http://creativecommons.org/licenses/by-sa/4.0/). 
<a rel="license" href="http://creativecommons.org/licenses/by-sa/4.0/"><img alt="Creative Commons License" style="border-width:0" src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" /></a>

