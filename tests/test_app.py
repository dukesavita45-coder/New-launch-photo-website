import os
import re
import json
import pytest

from app import app, ENQUIRIES_FILE


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_health_endpoint(client):
    res = client.get("/health")
    assert res.status_code == 200
    data = res.get_json()
    assert data["status"] == "ok"


def test_homepage_renders_required_sections_and_assets(client):
    res = client.get("/")
    assert res.status_code == 200
    html = res.get_data(as_text=True)

    # Required copy & branding
    assert "PUGAL STUDIO" in html
    assert "VALAPPADI" in html
    assert "Capture Your Special Moments Beautifully" in html
    assert "WEDDING PHOTOGRAPHY &amp; FILMS" in html
    assert "Every Love Story Deserves to Be Remembered" in html
    assert "Capturing your most beautiful moments, forever." in html
    assert "Moments That Last Forever" in html
    assert "Traditional Photography" in html
    assert "Candid Photography" in html
    assert "Wedding Films" in html
    assert "Album Stories" in html
    assert "₹35,000" in html
    assert "₹55,000" in html
    assert "₹1,00,000" in html
    assert "8526819404" in html

    # Verify all static image/css/js references exist and return 200
    static_paths = set(re.findall(r'(?:src|href)="(/static/[^"]+)"', html))
    assert len(static_paths) >= 20
    for path in static_paths:
        asset_res = client.get(path)
        assert asset_res.status_code == 200, f"Missing static asset: {path}"


def test_gallery_api_pagination_and_categories(client):
    for cat in ("traditional", "candid"):
        res = client.get(f"/api/gallery/{cat}?offset=0&limit=12")
        assert res.status_code == 200
        data = res.get_json()
        assert data["category"] == cat
        assert len(data["items"]) == 12
        assert data["total"] > 12
        assert data["has_more"] is True

    films_res = client.get("/api/gallery/films")
    assert films_res.status_code == 200
    assert len(films_res.get_json()["items"]) == 6

    albums_res = client.get("/api/gallery/albums")
    assert albums_res.status_code == 200
    alb_data = albums_res.get_json()
    assert len(alb_data["pdfs"]) == 2
    assert len(alb_data["spreads"]) >= 3


def test_enquiry_validation_and_submission(client, tmp_path, monkeypatch):
    tmp_file = tmp_path / "enquiries.json"
    monkeypatch.setattr("app.ENQUIRIES_FILE", str(tmp_file))

    bad_res = client.post("/api/enquire", json={"name": "A", "phone": "123"})
    assert bad_res.status_code == 400

    ok_res = client.post(
        "/api/enquire",
        json={
            "name": "Arjun & Priya",
            "phone": "9876543210",
            "event_date": "2027-02-14",
            "location": "Valappadi",
            "package": "Package 3 – Premium (₹1,00,000)",
            "message": "Muhurtham and Reception",
        },
    )
    assert ok_res.status_code == 200
    body = ok_res.get_json()
    assert body["ok"] is True

    saved = json.loads(tmp_file.read_text(encoding="utf-8"))
    assert len(saved) == 1
    assert saved[0]["name"] == "Arjun & Priya"
