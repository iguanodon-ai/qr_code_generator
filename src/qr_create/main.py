"""QR Code Generator with Custom Logo Overlay.

This module generates high-resolution QR codes with a circular logo overlay,
suitable for printing on large formats such as A0 posters.
"""

from pathlib import Path

import typer
from qr_create.qr_generator import create_complete_qr, QRGenerationError
from qr_create.config import (
    DEFAULT_BOX_SIZE,
    DEFAULT_OUTPUT_FILENAME,
    DEFAULT_QR_PIXELS,
    DEFAULT_QR_URL,
    LOGO_DEFAULT_PATH,
)

app = typer.Typer(help="Generate high-resolution QR codes with custom logo overlays.")


def main() -> None:
    """Generate a QR code with logo overlay and save to file."""
    app()


@app.command()
def generate(
    url: str = typer.Option(
        DEFAULT_QR_URL,
        "--url",
        "-u",
        help="The URL to encode in the QR code",
    ),
    logo: str = typer.Option(
        LOGO_DEFAULT_PATH,
        "--image",
        "-i",
        help="Path to the logo image file",
    ),
    output: Path = typer.Option(
        DEFAULT_OUTPUT_FILENAME, "--output", "-o", help="Output file path"
    ),
    size: int = typer.Option(
        DEFAULT_QR_PIXELS, "--size", "-s", help="Output size in pixels"
    ),
) -> None:
    """Generate a QR code with logo overlay.

    Creates a high-resolution QR code with a circular logo centred in the middle.
    The output is suitable for printing on large formats such as A0 posters.
    """
    try:
        create_complete_qr(url, logo, str(output), size, DEFAULT_BOX_SIZE)
        typer.secho(f"✓ QR code saved as {output}", fg=typer.colors.GREEN)
    except QRGenerationError as e:
        typer.secho(f"✗ Error: {str(e)}", fg=typer.colors.RED)
        raise typer.Exit(code=1)


if __name__ == "__main__":
    main()
