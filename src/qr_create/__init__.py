"""QR Generator Package."""

__version__ = "1.0.0"
__author__ = "Your Name"

# Public API exports
from .qr_generator import (
    generate_qr_code,
    create_logo_overlay,
    combine_qr_and_logo,
    create_complete_qr,
    QRGenerationError,
    InvalidLogoError,
    InvalidURLError,
)

# Configuration
from .config import (
    DEFAULT_QR_PIXELS,
    DEFAULT_BOX_SIZE,
    QR_VERSION,
    DEFAULT_BORDER_SIZE,
    LOGO_SCALE_FACTOR,
    BOX_SCALE_FACTOR,
    LOGO_DEFAULT_PATH,
)

__all__ = [
    "generate_qr_code",
    "create_logo_overlay",
    "combine_qr_and_logo",
    "create_complete_qr",
    "QRGenerationError",
    "InvalidLogoError",
    "InvalidURLError",
    "DEFAULT_QR_PIXELS",
    "DEFAULT_BOX_SIZE",
    "QR_VERSION",
    "DEFAULT_BORDER_SIZE",
    "LOGO_SCALE_FACTOR",
    "BOX_SCALE_FACTOR",
    "LOGO_DEFAULT_PATH",
]
