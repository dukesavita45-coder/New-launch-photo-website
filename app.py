import os
import psycopg
from datetime import datetime, timezone
from flask import Flask, jsonify, render_template, request

from data.studio_data import (
    ADDON_SERVICES,
    CATEGORIES,
    PACKAGES,
    SAMPLE_LINKS,
    STUDIO_INFO,
    get_gallery_data,
)

app = Flask(__name__)
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 60 * 60 * 24 * 7


@app.after_request
def add_security_and_cache_headers(response):
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
    response.headers.setdefault(
        "Referrer-Policy", "strict-origin-when-cross-origin"
    )
    return response


def save_enquiry_to_database(entry):
    database_url = os.environ.get("DATABASE_URL")

    if not database_url:
        raise RuntimeError("DATABASE_URL is not configured")

    # Support both PostgreSQL URL formats
    if database_url.startswith("postgres://"):
        database_url = database_url.replace(
            "postgres://", "postgresql://", 1
        )

    with psycopg.connect(database_url, connect_timeout=10) as conn:
        with conn.cursor() as cur:

            cur.execute("""
                CREATE TABLE IF NOT EXISTS enquiries (
                    id TEXT PRIMARY KEY,
                    created_at TIMESTAMPTZ NOT NULL,
                    name TEXT NOT NULL,
                    phone TEXT NOT NULL,
                    event_date TEXT,
                    location TEXT,
                    package TEXT,
                    message TEXT
                )
            """)

            cur.execute("""
                INSERT INTO enquiries (
                    id, created_at, name, phone,
                    event_date, location, package, message
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                entry["id"],
                entry["created_at"],
                entry["name"],
                entry["phone"],
                entry["event_date"],
                entry["location"],
                entry["package"],
                entry["message"],
            ))


@app.route("/")
def home():
    gallery = get_gallery_data()
    return render_template(
        "index.html",
        studio=STUDIO_INFO,
        categories=CATEGORIES,
        packages=PACKAGES,
        addons=ADDON_SERVICES,
        sample_links=SAMPLE_LINKS,
        initial_traditional=gallery["traditional"][:12],
        initial_candid=gallery["candid"][:12],
        total_traditional=len(gallery["traditional"]),
        total_candid=len(gallery["candid"]),
        films=gallery["films"],
        albums_pdf=gallery["albums_pdf"],
        album_spreads=gallery["album_spreads"],
    )


@app.route("/api/gallery/<category>")
def api_gallery(category: str):
    gallery = get_gallery_data()

    if category not in ("traditional", "candid", "films", "albums"):
        return jsonify({"error": "Unknown gallery category"}), 404

    if category == "films":
        return jsonify({
            "category": "films",
            "items": gallery["films"],
            "total": len(gallery["films"]),
        })

    if category == "albums":
        return jsonify({
            "category": "albums",
            "spreads": gallery["album_spreads"],
            "pdfs": gallery["albums_pdf"],
        })

    items = gallery[category]

    try:
        offset = max(0, int(request.args.get("offset", 0)))
        limit = min(50, max(1, int(request.args.get("limit", 12))))
    except ValueError:
        offset, limit = 0, 12

    slice_items = items[offset: offset + limit]

    return jsonify({
        "category": category,
        "items": slice_items,
        "offset": offset,
        "limit": limit,
        "total": len(items),
        "has_more": (offset + len(slice_items)) < len(items),
    })


@app.route("/api/enquire", methods=["POST"])
def api_enquire():
    payload = request.get_json(silent=True) or request.form.to_dict()

    name = (payload.get("name") or "").strip()
    phone = (payload.get("phone") or "").strip()
    event_date = (payload.get("event_date") or "").strip()
    location = (payload.get("location") or "").strip()
    package = (payload.get("package") or "").strip()
    message = (payload.get("message") or "").strip()

    if len(name) < 2:
        return jsonify({
            "ok": False,
            "error": "Please enter your name.",
        }), 400

    digits = "".join(ch for ch in phone if ch.isdigit())

    if len(digits) < 10:
        return jsonify({
            "ok": False,
            "error": "Please enter a valid 10-digit phone or WhatsApp number.",
        }), 400

    now = datetime.now(timezone.utc)

    entry = {
        "id": now.strftime("%Y%m%d%H%M%S%f"),
        "created_at": now.isoformat(),
        "name": name,
        "phone": phone,
        "event_date": event_date,
        "location": location,
        "package": package,
        "message": message,
    }

    try:
        save_enquiry_to_database(entry)

    except Exception:
        app.logger.exception("Failed to save customer enquiry")
        return jsonify({
            "ok": False,
            "error": "We could not save your enquiry. Please try again later.",
        }), 503

    return jsonify({
        "ok": True,
        "enquiry_id": entry["id"],
        "message": (
            f"Thank you, {name}! Your wedding enquiry has been received "
            "by Pugal Studio, Valappadi. We will reach out to you shortly."
        ),
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "studio": "Pugal Studio - Valappadi",
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
