from io import BytesIO
from pathlib import Path
import uuid
from flask import Flask, render_template, request, send_file, url_for
from werkzeug.utils import secure_filename

from qr_create.config import (
    DEFAULT_BOX_SIZE,
    DEFAULT_OUTPUT_FILENAME,
    DEFAULT_QR_PIXELS,
    DEFAULT_QR_URL,
    LOGO_DEFAULT_PATH,
)
from qr_create.qr_generator import QRGenerationError, create_complete_qr, get_default_logo_path

app = Flask(__name__)

# Configuration
APP_ROOT = Path(__file__).resolve().parent
UPLOAD_FOLDER = APP_ROOT / "uploads"
UPLOAD_FOLDER.mkdir(exist_ok=True)


def template_context(**kwargs):
    """Shared template values so the form and preview always reflect runtime defaults."""
    context = {
        "default_url": DEFAULT_QR_URL,
        "default_size": DEFAULT_QR_PIXELS,
        "default_logo_name": Path(LOGO_DEFAULT_PATH).name,
        "default_logo_url": url_for("default_logo"),
        "download_name": DEFAULT_OUTPUT_FILENAME,
        "error": None,
    }
    context.update(kwargs)
    return context


@app.route("/")
def index():
    return render_template("index.html", **template_context())


@app.route("/assets/default-logo")
def default_logo():
    return send_file(get_default_logo_path(), mimetype="image/png")


@app.route("/generate", methods=["POST"])
def generate():
    url = request.form.get("url", DEFAULT_QR_URL)
    size_input = request.form.get("size", str(DEFAULT_QR_PIXELS))

    try:
        size = int(size_input)
    except (TypeError, ValueError):
        return render_template(
            "index.html",
            **template_context(url_value=url, size_value=size_input, error="Output size must be a whole number."),
        ), 400

    logo_file = request.files.get("logo")
    temporary_logo_path = None

    if logo_file and logo_file.filename != "":
        original_name = secure_filename(logo_file.filename)
        suffix = Path(original_name).suffix or ".png"
        temporary_logo_path = UPLOAD_FOLDER / f"{uuid.uuid4()}{suffix}"
        logo_file.save(temporary_logo_path)

    try:
        img = create_complete_qr(
            url=url,
            logo_path=str(temporary_logo_path) if temporary_logo_path else None,
            size=size,
            box_size=DEFAULT_BOX_SIZE,
        )
        if img is None:
            raise QRGenerationError("QR generation did not return an image")

        buffer = BytesIO()
        img.save(buffer, "PNG")
        buffer.seek(0)

        return send_file(
            buffer,
            as_attachment=True,
            download_name=DEFAULT_OUTPUT_FILENAME,
            mimetype="image/png",
        )
    except QRGenerationError as error:
        return render_template(
            "index.html",
            **template_context(
                error=str(error),
                url_value=url,
                size_value=size_input,
            ),
        ), 400
    finally:
        if temporary_logo_path and temporary_logo_path.exists():
            temporary_logo_path.unlink()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
