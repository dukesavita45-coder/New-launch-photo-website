# Pugal Studio – Valappadi | Luxury Wedding Photography Website

Official Flask + HTML/CSS/JS website for **Pugal Studio, Valappadi**, featuring a Blush Pink (`#F6DCE5`), Champagne Gold (`#D4AF37`), Rose Gold (`#B76E79`), Ivory (`#FFF9F5`), and Deep Wine Brown (`#4A1720`) luxury wedding design.

All photographs, wedding films, and album samples are 100% authentic Pugal Studio originals retrieved from:
- Traditional Photography: `https://sites.google.com/view/pugal-studio/traditional-photography`
- Candid Photography: `https://sites.google.com/view/pugal-studio/candid-photography`
- Wedding Films (Candid Videography): `https://sites.google.com/view/pugal-studio/home`
- Album Samples: `https://sites.google.com/view/pugal-studio/album-sample`

## Run Locally

```bash
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

## Free Full-Time (24/7) Deployment Options

### Option 1: Render (Free Cloud Web Service — Recommended)
`render.yaml` and `Procfile` are already configured.
1. Push this project folder to a GitHub repository.
2. Sign in to [Render](https://render.com) (free account) -> **New +** -> **Blueprint** (or **Web Service**) -> connect your GitHub repo.
3. Render automatically reads `render.yaml`, installs `requirements.txt`, and launches Gunicorn (`gunicorn app:app`).
4. **Keep it awake 24/7 for free:** Sign up at [UptimeRobot](https://uptimerobot.com) (free) and add an HTTP monitor pinging `https://<your-app>.onrender.com/health` every 5–10 minutes.

### Option 2: PythonAnywhere (Free Always-On Flask Hosting)
1. Create a free Beginner account on [PythonAnywhere](https://www.pythonanywhere.com).
2. Upload the project folder (or `git clone` from GitHub) and create a virtualenv with `pip install -r requirements.txt`.
3. Under **Web -> Add a new web app -> Manual configuration (Python 3.12)**, point the WSGI file to import `app as application` from `app.py`, and map `/static/` to `<project>/static`.
4. Reload your web app to get a permanent `https://<username>.pythonanywhere.com` URL.

### Option 3: Vercel (Free Serverless Hosting)
`vercel.json` is included. Push to GitHub and import the project in [Vercel](https://vercel.com) for an instant `https://<project>.vercel.app` link.
