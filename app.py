import os
import secrets
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, abort, render_template, send_from_directory

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

SUPABASE_URL = os.getenv("SUPABASE_URL", "")
SUPABASE_ANON_KEY = os.getenv("SUPABASE_ANON_KEY", "")
BOOK_PDFS = {
    "1984.pdf",
    "a-culpa-e-das-estrelas.pdf",
    "harry-potter-prisioneiro-de-azkaban.pdf",
    "o-pequeno-principe.pdf",
    "orgulho-preconceito-zumbis.pdf",
}


@app.route("/")
def home():
    return render_template(
        "index.html",
        supabase_url=SUPABASE_URL,
        supabase_anon_key=SUPABASE_ANON_KEY,
    )


@app.route("/<filename>")
def book_pdf(filename):
    if filename not in BOOK_PDFS:
        abort(404)
    return send_from_directory(BASE_DIR, filename)


if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1", port=5000)
