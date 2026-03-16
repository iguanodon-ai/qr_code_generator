"""QR Code Generator Configuration."""

DEFAULT_QR_URL = "https://huggingface.co/datasets/palmaoui/AladdinBench"
DEFAULT_OUTPUT_FILENAME = "qr_code.png"

# QR Code Configuration
DEFAULT_QR_PIXELS = 4000  # Final output size in pixels (A0 suitable)
DEFAULT_BOX_SIZE = 30  # Size of each QR module (higher = higher resolution)
QR_VERSION = 8  # QR code version (controls data capacity)
DEFAULT_BORDER_SIZE = 6  # Border width in modules

# Logo Processing Configuration
LOGO_SCALE_FACTOR = 0.65  # Logo is 65% of box size
BOX_SCALE_FACTOR = 0.25  # Box is 25% of QR size
LOGO_DEFAULT_PATH = "genie.png"
