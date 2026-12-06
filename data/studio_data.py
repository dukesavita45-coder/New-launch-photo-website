import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATIC_IMAGES_DIR = os.path.join(BASE_DIR, "static", "images")
MEDIA_META_PATH = os.path.join(BASE_DIR, "data", "media_meta.json")

EXCLUDED_FILES = {"trad-07.jpg", "trad-09.jpg", "cand-39.jpg"}

# Curated ordering so the finest full-bleed couple & bridal portraits appear first
FEATURED_TRADITIONAL = [
    "trad-32.jpg", "trad-20.jpg", "trad-21.jpg", "trad-22.jpg",
    "trad-35.jpg", "trad-36.jpg", "trad-17.jpg", "trad-25.jpg",
    "trad-33.jpg", "trad-37.jpg", "trad-02.jpg", "trad-04.jpg",
    "trad-11.jpg", "trad-12.jpg", "trad-19.jpg", "trad-23.jpg",
]

FEATURED_CANDID = [
    "cand-68.jpg", "cand-69.jpg", "cand-87.jpg", "cand-70.jpg",
    "cand-67.jpg", "cand-60.jpg", "cand-86.jpg", "cand-85.jpg",
    "cand-71.jpg", "cand-77.jpg", "cand-48.jpg", "cand-51.jpg",
    "cand-84.jpg", "cand-92.jpg", "cand-50.jpg", "cand-47.jpg",
]

ALBUM_SPREAD_IMAGES = ["cand-40.jpg", "cand-38.jpg", "cand-93.jpg", "cand-37.jpg"]

SAMPLE_LINKS = {
    "traditional": "https://sites.google.com/view/pugal-studio/traditional-photography",
    "candid": "https://sites.google.com/view/pugal-studio/candid-photography",
    "films": "https://sites.google.com/view/pugal-studio/home",
    "albums": "https://sites.google.com/view/pugal-studio/album-sample",
}

STUDIO_INFO = {
    "name": "PUGAL STUDIO",
    "location": "Valappadi",
    "full_location": "Valappadi, Salem District, Tamil Nadu",
    "tagline": "Capture Your Special Moments Beautifully",
    "phone": "8526819404",
    "phone_display": "+91 85268 19404",
    "whatsapp_number": "918526819404",
    "hero_image": "images/candid/cand-68.jpg",
    "hero_secondary": "images/candid/cand-69.jpg",
    "logo_image": "images/brand/pugal-logo.png",
}

CATEGORIES = [
    {
        "id": "traditional",
        "title": "Traditional Photography",
        "subtitle": "Sacred Muhurtham Rituals & Heritage",
        "cover": "images/traditional/trad-32.jpg",
        "sample_url": SAMPLE_LINKS["traditional"],
        "badge": "Timeless Heritage",
    },
    {
        "id": "candid",
        "title": "Candid Photography",
        "subtitle": "Unscripted Emotion & Golden Light",
        "cover": "images/candid/cand-87.jpg",
        "sample_url": SAMPLE_LINKS["candid"],
        "badge": "Pure Emotion",
    },
    {
        "id": "films",
        "title": "Wedding Films",
        "subtitle": "Cinematic Teasers & Highlight Reels",
        "cover": "images/films/film-01.jpg",
        "sample_url": SAMPLE_LINKS["films"],
        "badge": "4K Cinema",
    },
    {
        "id": "albums",
        "title": "Album Stories",
        "subtitle": "Heirloom Handcrafted Spreads",
        "cover": "images/candid/cand-40.jpg",
        "sample_url": SAMPLE_LINKS["albums"],
        "badge": "Bespoke Print",
    },
]

PACKAGES = [
    {
        "id": "package-1",
        "name": "Package 1",
        "tier": "Essential Elegance",
        "price": "₹35,000",
        "featured": False,
        "coverage": [
            "Traditional Photography – 1",
            "Traditional Videography – 1",
        ],
        "outputs": [
            "12×36 Album – 1 No. (40 Sheets)",
            "Wedding Highlight Video",
            "64 GB HD Pendrive – Full-length edited video + all photos soft copy",
            "Pre-wedding or Post-wedding Shoot – 1 Day",
            "12×18 Family Photo Frame – 1 No.",
            "Calendar – 1 No.",
            "Mini Album – 1 No.",
            "Invitation Video Reels",
        ],
    },
    {
        "id": "package-2",
        "name": "Package 2",
        "tier": "Signature Romance",
        "price": "₹55,000",
        "featured": False,
        "coverage": [
            "Traditional Photography – 1",
            "Traditional Videography – 1",
            "Candid Photography – 1",
        ],
        "outputs": [
            "12×36 Album – 1 No. (40 Sheets)",
            "16×24 Album – 1 No. (20 Sheets)",
            "Wedding Highlight Video",
            "64 GB HD Pendrive – Full-length edited video + all photos soft copy",
            "Pre-wedding or Post-wedding Shoot – 1 Day",
            "12×18 Family Photo Frame – 1 No.",
            "Calendar – 1 No.",
            "Mini Album – 2 No.",
            "Invitation Video Reels",
        ],
    },
    {
        "id": "package-3",
        "name": "Package 3 – Premium",
        "tier": "Royal Luxury Collection",
        "price": "₹1,00,000",
        "featured": True,
        "coverage": [
            "Traditional Photography – 1",
            "Traditional Videography – 1",
            "Candid Photography – 1",
            "Candid Videography – 1",
            "Drone (Helicam) – 1",
        ],
        "outputs": [
            "12×36 Album – 1 No. (40 Sheets)",
            "16×24 Album – 1 No. (20 Sheets)",
            "Wedding Highlight Video",
            "64 GB HD Pendrive – Full-length edited video + all photos soft copy",
            "Pre-wedding or Post-wedding Shoot – 1 Day",
            "12×18 Family Photo Frame – 1 No.",
            "Calendar – 1 No.",
            "Mini Album – 2 No.",
            "Invitation Video Reels",
        ],
    },
]

ADDON_SERVICES = [
    {"name": "Candid Photographer (Tier I)", "price": "₹15,000", "unit": "per event", "icon": "camera"},
    {"name": "Candid Photographer (Signature)", "price": "₹25,000", "unit": "per event", "icon": "sparkles"},
    {"name": "Traditional Photographer", "price": "₹8,000", "unit": "per event", "icon": "aperture"},
    {"name": "Traditional Videographer", "price": "₹8,000", "unit": "per event", "icon": "video"},
    {"name": "Drone (Helicam)", "price": "₹15,000", "unit": "per event", "icon": "compass"},
    {"name": "Extra Luxury Album", "price": "₹15,000", "unit": "per album", "icon": "book"},
    {"name": "Live Streaming", "price": "₹10,000", "unit": "per event", "icon": "radio"},
    {"name": "LED Wall (10×8)", "price": "₹15,000", "unit": "per event", "icon": "monitor"},
]


def _ordered_photos(subfolder: str, featured_first: list[str], exclude_extra: set[str] | None = None) -> list[dict]:
    folder = os.path.join(STATIC_IMAGES_DIR, subfolder)
    if not os.path.isdir(folder):
        return []
    excluded = set(EXCLUDED_FILES)
    if exclude_extra:
        excluded |= exclude_extra

    all_files = sorted(
        f for f in os.listdir(folder)
        if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")) and f not in excluded
    )
    ordered = [f for f in featured_first if f in all_files]
    ordered += [f for f in all_files if f not in ordered]

    label = "Traditional Wedding" if subfolder == "traditional" else "Candid Wedding"
    return [
        {
            "filename": fname,
            "src": f"images/{subfolder}/{fname}",
            "alt": f"Pugal Studio {label} Photograph — {idx}",
            "category": subfolder,
        }
        for idx, fname in enumerate(ordered, 1)
    ]


def load_media_meta() -> dict:
    if os.path.exists(MEDIA_META_PATH):
        with open(MEDIA_META_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"films": [], "albums": []}


def get_gallery_data() -> dict:
    meta = load_media_meta()
    traditional = _ordered_photos("traditional", FEATURED_TRADITIONAL)
    candid = _ordered_photos("candid", FEATURED_CANDID, exclude_extra=set(ALBUM_SPREAD_IMAGES))

    album_spreads = [
        {
            "filename": fname,
            "src": f"images/candid/{fname}",
            "alt": f"Pugal Studio Wedding Album Spread {idx}",
            "title": f"Bespoke Album Spread #{idx}",
        }
        for idx, fname in enumerate(ALBUM_SPREAD_IMAGES, 1)
        if os.path.exists(os.path.join(STATIC_IMAGES_DIR, "candid", fname))
    ]

    return {
        "traditional": traditional,
        "candid": candid,
        "films": meta.get("films", []),
        "albums_pdf": meta.get("albums", []),
        "album_spreads": album_spreads,
    }
