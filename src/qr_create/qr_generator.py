"""Core QR Generation Functions."""

from pathlib import Path
from typing import Optional, Union

import qrcode
import qrcode.constants
from PIL import Image, ImageDraw

from .config import (
    DEFAULT_QR_PIXELS,
    DEFAULT_BOX_SIZE,
    QR_VERSION,
    DEFAULT_BORDER_SIZE,
    LOGO_SCALE_FACTOR,
    BOX_SCALE_FACTOR,
    LOGO_DEFAULT_PATH,
)


# Custom exceptions
class QRGenerationError(Exception):
    """Custom exception for QR generation related errors."""

    pass


class InvalidLogoError(QRGenerationError):
    """Raised when logo file is invalid or inaccessible."""

    pass


class InvalidURLError(QRGenerationError):
    """Raised when URL is invalid."""

    pass


PROJECT_ROOT = Path(__file__).resolve().parents[2]


def get_default_logo_path() -> Path:
    """Return the built-in logo path regardless of the current working directory."""
    return PROJECT_ROOT / LOGO_DEFAULT_PATH


def resolve_logo_path(logo_path: Optional[str]) -> Optional[Path]:
    """Resolve a custom or default logo path into an absolute filesystem path."""
    if logo_path is None or not str(logo_path).strip():
        return get_default_logo_path()

    candidate = Path(logo_path).expanduser()
    if candidate.is_absolute():
        return candidate

    cwd_candidate = Path.cwd() / candidate
    if cwd_candidate.exists() or candidate != Path(LOGO_DEFAULT_PATH):
        return cwd_candidate

    return get_default_logo_path()


def normalize_url(url: str) -> str:
    """Trim and validate the URL input."""
    normalized = url.strip()
    if not normalized:
        raise InvalidURLError("URL must not be empty")
    return normalized


def validate_positive_size(value: int, label: str) -> int:
    """Ensure image sizing inputs stay positive for both CLI and web callers."""
    if value <= 0:
        raise QRGenerationError(f"{label} must be a positive integer")
    return value


def generate_qr_code(
    url: str, pixels: int = DEFAULT_QR_PIXELS, box_size: int = DEFAULT_BOX_SIZE
) -> Image.Image:
    """Generate a high-resolution QR code image.

    Args:
        url: The URL to encode in the QR code.
        pixels: The desired output size in pixels (width and height).
        box_size: The size of each QR module in pixels.

    Returns:
        A PIL Image object containing the QR code in RGBA format.

    Raises:
        InvalidURLError: If URL is empty or invalid.
    """
    normalized_url = normalize_url(url)
    validated_pixels = validate_positive_size(pixels, "Output size")
    validated_box_size = validate_positive_size(box_size, "Box size")

    qr = qrcode.QRCode(
        version=QR_VERSION,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=validated_box_size,
        border=DEFAULT_BORDER_SIZE,
    )
    qr.add_data(normalized_url)
    qr.make(fit=True)

    qr_img = qr.make_image(fill_color="black", back_color="white").convert("RGBA")  # type: ignore
    return qr_img.resize((validated_pixels, validated_pixels), Image.Resampling.NEAREST)


def create_logo_overlay(
    logo_path: str,
    qr_size: int = DEFAULT_QR_PIXELS,
    logo_scale: float = LOGO_SCALE_FACTOR,
    box_scale: float = BOX_SCALE_FACTOR,
) -> Image.Image:
    """Create a circular logo overlay for the QR code.

    The logo is placed within a circular white background to ensure
    QR code readability whilst displaying the logo prominently.

    Args:
        logo_path: Path to the logo image file.
        qr_size: Size of the QR code in pixels (used to calculate proportions).
        logo_scale: Scale factor for logo size relative to box.
        box_scale: Scale factor for box size relative to QR.

    Returns:
        A PIL Image object containing the logo within a circular white background.

    Raises:
        InvalidLogoError: If logo file is invalid or inaccessible.
    """
    resolved_logo_path = resolve_logo_path(logo_path)
    if resolved_logo_path is None:
        raise InvalidLogoError("Logo path must not be empty")

    try:
        logo = Image.open(resolved_logo_path).convert("RGBA")
    except (IOError, OSError) as e:
        raise InvalidLogoError(f"Cannot open logo file: {resolved_logo_path}") from e

    # Calculate sizes: box is box_scale of QR width, logo is logo_scale of box
    box_size = int(qr_size * box_scale)
    logo_size = int(box_size * logo_scale)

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


def create_complete_qr(
    url: str,
    logo_path: Optional[str] = None,
    output_path: Optional[str] = None,
    size: int = DEFAULT_QR_PIXELS,
    box_size: int = DEFAULT_BOX_SIZE,
) -> Union[Image.Image, None]:
    """Complete workflow: generate, process, and optionally save QR code.

    Args:
        url: URL to encode in QR code
        logo_path: Path to logo image file (optional)
        output_path: Path to save output file (optional)
        size: Desired output size in pixels
        box_size: QR module size in pixels

    Returns:
        PIL Image object if output_path not provided, else None

    Raises:
        QRGenerationError: If generation fails due to any reason
    """
    try:
        normalized_url = normalize_url(url)
        validated_size = validate_positive_size(size, "Output size")
        validated_box_size = validate_positive_size(box_size, "Box size")
        resolved_logo_path = resolve_logo_path(logo_path)

        # Generate base QR code
        qr_img = generate_qr_code(normalized_url, validated_size, validated_box_size)

        # If logo provided, add overlay
        if resolved_logo_path:
            logo_overlay = create_logo_overlay(str(resolved_logo_path), validated_size)
            final_img = combine_qr_and_logo(qr_img, logo_overlay)
        else:
            final_img = qr_img

        # Save to file if output path specified
        if output_path:
            # Ensure directory exists
            output_file = Path(output_path).expanduser()
            output_dir = output_file.parent
            output_dir.mkdir(parents=True, exist_ok=True)
            final_img.save(output_file)

        return final_img if not output_path else None

    except (InvalidURLError, InvalidLogoError) as e:
        raise  # Re-raise our custom exceptions
    except Exception as e:
        raise QRGenerationError(
            f"Unexpected error during QR generation: {str(e)}"
        ) from e
