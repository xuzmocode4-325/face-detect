# Face Detect

Small Django project for face detection with a simple frontend and theme assets.

**Quick overview:** This repository contains a Django application (`face_detector_app`) that serves a basic face detection demo, a `theme` app for static assets and styling, and a SQLite database for local development.

**Prerequisites:**
- **Python:** 3.8+ (use `python3` / `python` depending on your system)
- **pip** (or `pip3`)
- **Node.js & npm** (optional — only needed if you want to build the frontend assets from `theme/static_src`)
- **Docker** (optional — for containerized runs)

**Quick start (local development)**

1. Create and activate a virtual environment:

```zsh
python3 -m venv .venv
source .venv/bin/activate
```

2. Install Python dependencies:

```zsh
pip install -r requirements.txt
```

3. Apply migrations and run the development server:

```zsh
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
```

Open `http://127.0.0.1:8000/` in your browser.

**Build frontend assets (optional)**

If you want to build the CSS/assets from source (the project includes a `theme/static_src` folder with a `package.json`):

```zsh
cd theme/static_src
npm install
npm run build
cd -
```

Adjust the build command if the `package.json` defines a different script. Built files should be copied to `theme/static/` or to the location expected by Django's `staticfiles` configuration.

**Docker (optional)**

Build an image (from project root):

```zsh
docker build -t face-detect .
```

Run the container (map port 8000):

```zsh
docker run --rm -p 8000:8000 face-detect
```

Note: the included `Dockerfile` may assume certain build steps or environment variables. If you plan to use Docker for development, consider mounting your source into the container and/or running migrations inside the container.

**Run tests**

Run Django tests with:

```zsh
python manage.py test
```

**Project layout (important files)**

- `manage.py`: Django utility script.
- `face_detector/`: Django project configuration (settings, URLs, WSGI/ASGI).
- `face_detector_app/`: Main app with views, models, templates. Contains `templates/face_detector_app/index.html`.
- `theme/`: Theme app with `static/` and `static_src/` (Tailwind/PostCSS sources).
- `db.sqlite3`: Local SQLite database (already present for local dev).
- `requirements.txt`: Python dependencies.
- `Dockerfile`: Image definition for containerized runs.

**Notes & tips**
- If the site serves static files incorrectly in production, run `python manage.py collectstatic` and configure your web server appropriately.
- The repository already includes a SQLite DB for convenience; remove or replace it for production use.

**Contributing**

1. Fork or branch the repo
2. Create a topic branch for your change
3. Run tests and linters locally
4. Open a pull request describing your change

**License**

This project does not include a license file. Add a `LICENSE` file if you wish to make the license explicit (for example, `MIT`).

---

If you want, I can also:
- commit the README and create a Git commit
- add a minimal `LICENSE` (MIT)
- create a short `README` section that documents a Docker Compose workflow

Feel free to tell me which of these you want next.
