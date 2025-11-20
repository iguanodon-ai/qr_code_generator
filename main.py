"""QR Code Generator with Custom Logo Overlay.

This module generates high-resolution QR codes with a circular logo overlay,
suitable for printing on large formats such as A0 posters.
"""

from pathlib import Path

import qrcode
import qrcode.constants
import typer
from PIL import Image, ImageDraw
from typing_extensions import Annotated

# Configuration constants
QR_PIXELS = 4000  # Final output size in pixels (suitable for A0 printing)
BOX_SIZE = 30     # Size of each QR module (higher values = higher resolution)
QR_VERSION = 8    # QR code version (controls data capacity and module count)
BORDER_SIZE = 6   # Border width in modules

app = typer.Typer(help="Generate high-resolution QR codes with custom logo overlays.")


def generate_qr_code(url: str, pixels: int, box_size: int) -> Image.Image:
    """Generate a high-resolution QR code image.
    
    Args:
        url: The URL to encode in the QR code.
        pixels: The desired output size in pixels (width and height).
        box_size: The size of each QR module in pixels.
    
    Returns:
        A PIL Image object containing the QR code in RGBA format.
    """
    qr = qrcode.QRCode(
        version=QR_VERSION,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=box_size,
        border=BORDER_SIZE,
    )
    qr.add_data(url)
    qr.make(fit=True)
    
    qr_img = qr.make_image(fill_color="black", back_color="white").convert("RGBA")  # type: ignore
    return qr_img.resize((pixels, pixels), Image.Resampling.NEAREST)


def create_logo_overlay(logo_path: str, qr_size: int) -> Image.Image:
    """Create a circular logo overlay for the QR code.
    
    The logo is placed within a circular white background to ensure
    QR code readability whilst displaying the logo prominently.
    
    Args:
        logo_path: Path to the logo image file.
        qr_size: Size of the QR code in pixels (used to calculate proportions).
    
    Returns:
        A PIL Image object containing the logo within a circular white background.
    """
    logo = Image.open(logo_path).convert("RGBA")
    
    # Calculate sizes: box is 25% of QR width, logo is 65% of box
    box_size = qr_size // 4
    logo_size = int(box_size * 0.65)
    
    # Resize logo with high-quality resampling
    logo = logo.resize((logo_size, logo_size), Image.Resampling.LANCZOS)
    
    # Create circular white background
    logo_box = Image.new("RGBA", (box_size, box_size), (255, 255, 255, 0))
    draw = ImageDraw.Draw(logo_box)
    draw.ellipse((0, 0, box_size, box_size), fill="white")
    
    # Centre logo on circular background
    logo_pos = ((box_size - logo_size) // 2, (box_size - logo_size) // 2)
    logo_box.paste(logo, logo_pos, logo)
    
    return logo_box


def combine_qr_and_logo(qr_img: Image.Image, logo_overlay: Image.Image) -> Image.Image:
    """Combine QR code with logo overlay.
    
    The logo is centred on the QR code, utilising the error correction
    capability of QR codes to maintain scannability.
    
    Args:
        qr_img: The QR code image.
        logo_overlay: The logo overlay with circular background.
    
    Returns:
        The combined image with logo overlaid on the QR code.
    """
    qr_size = qr_img.size[0]
    logo_size = logo_overlay.size[0]
    
    # Calculate centre position
    pos = ((qr_size - logo_size) // 2, (qr_size - logo_size) // 2)
    qr_img.paste(logo_overlay, pos, logo_overlay)
    
    return qr_img


def main() -> None:
    """Generate a QR code with logo overlay and save to file."""
    app()


@app.command()
def generate(
    url: Annotated[str, typer.Option("--url", "-u", help="The URL to encode in the QR code")] = "https://huggingface.co/datasets/palmaoui/AladdinBench",
    logo: Annotated[Path, typer.Option("--image", "-i", help="Path to the logo image file", exists=True, dir_okay=False)] = Path("genie.png"),
    output: Annotated[Path, typer.Option("--output", "-o", help="Output file path")] = Path("qr_code.png"),
    size: Annotated[int, typer.Option("--size", "-s", help="Output size in pixels")] = QR_PIXELS,
) -> None:
    """Generate a QR code with logo overlay.
    
    Creates a high-resolution QR code with a circular logo centred in the middle.
    The output is suitable for printing on large formats such as A0 posters.
    """
    # Generate base QR code
    qr_img = generate_qr_code(url, size, BOX_SIZE)
    
    # Create logo overlay
    logo_overlay = create_logo_overlay(str(logo), size)
    
    # Combine and save
    final_img = combine_qr_and_logo(qr_img, logo_overlay)
    final_img.save(output)
    typer.secho(f"✓ QR code saved as {output}", fg=typer.colors.GREEN)


if __name__ == "__main__":
    main()