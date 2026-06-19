 # Content Delivery System

## Project Overview
This repository contains a lightweight Content Delivery System (CDS) prototype built with Flask. It demonstrates file upload, durable metadata storage, download endpoints, a simple in-memory edge-cache simulation (hit/miss logging), and an admin panel for file and cache management. The project is intended as a deliverable for a system design case study and as a runnable demo.

## Setup Instructions
1. Create and activate a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Upgrade pip and install dependencies:

```bash
python -m pip install --upgrade pip
pip install Flask
```

3. Ensure the `uploads/` directory exists (the app will create it automatically on first upload).

## Dependencies
- Python 3.8+ (3.10/3.11 recommended)
- Flask

You can create a minimal `requirements.txt`:

```
Flask>=3.0.0
```

## Execution Steps
1. Activate the virtual environment (if not already active):

```bash
source .venv/bin/activate
```

2. Run the Flask app:

```bash
python app.py
```

3. Open the UI in your browser:
- Main: http://127.0.0.1:5000/
- Admin: http://127.0.0.1:5000/admin

## Additional Project Details
- `app.py`: Main Flask application implementing upload, download, cache simulation, and admin routes.
- `templates/`: HTML templates (`index.html`, `upload.html`, `admin.html`).
- `uploads/`: Directory where uploaded files are stored.
- `database.db`: SQLite file storing metadata: `(id, filename, filepath, upload_date, downloads)`.
- Cache: in-memory Python `dict` used to simulate edge cache entries. Cache is ephemeral and cleared on app restart.
- Admin panel: basic UI for deleting files and clearing cache. Currently there is no authentication—add auth for production.
- API: simple endpoints are provided for scripted upload/download; use the UI or cURL examples below.

### Quick cURL examples
- Upload:

```bash
curl -X POST -F "file=@/path/to/file.pdf" http://127.0.0.1:5000/upload
```

- Download (by id):

```bash
curl -O http://127.0.0.1:5000/download/1
```

- Admin delete (POST):

```bash
curl -X POST http://127.0.0.1:5000/admin/delete/1
```

### Notes and next steps
- `database.db` persists metadata between runs; delete it to reset state.
- Consider adding authentication for `/admin`, using Redis for shared cache, and moving file storage to S3 for production.

## Deployment & Hosting

Use any of these provider links to host your Flask app on the web:

- Heroku: https://heroku.com
- PythonAnywhere: https://www.pythonanywhere.com
- Render: https://render.com
- AWS Elastic Beanstalk: https://aws.amazon.com/elasticbeanstalk/
- Google Cloud Run: https://cloud.google.com/run
- DigitalOcean App Platform: https://www.digitalocean.com/products/app-platform/
- Replit: https://replit.com

### Option 1: Heroku (Free tier available)
1. Create a Heroku account: https://heroku.com
2. Install Heroku CLI and log in
3. Create a `Procfile` in project root:
```
web: python app.py
```
4. Create `runtime.txt`:
```
python-3.11.0
```
5. Push to Heroku:
```bash
heroku create <app-name>
git push heroku main
heroku open
```

### Option 2: PythonAnywhere
1. Sign up: https://www.pythonanywhere.com
2. Upload your project files
3. Create a web app, configure Flask settings, and reload
4. Your app will be live at `<username>.pythonanywhere.com`

### Option 3: Render
1. Sign up: https://render.com
2. Create a new Web Service and connect your GitHub repo
3. Set runtime to Python 3.11 and start command: `python app.py`
4. Deploy and your app gets a live URL

### Option 4: AWS (Elastic Beanstalk)
1. Create AWS account: https://aws.amazon.com
2. Use Elastic Beanstalk to deploy Flask apps
3. Follow: https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/create-deploy-python-flask.html

### Option 5: Google Cloud Run
1. Create Google Cloud account: https://cloud.google.com
2. Containerize with Docker and deploy via Cloud Run
3. Your app runs serverless with auto-scaling

### Option 6: DigitalOcean (App Platform)
1. Sign up: https://www.digitalocean.com
2. Create App Platform project and connect your GitHub repo
3. Set build/run commands and deploy

### Option 7: Replit (Easiest for quick sharing)
1. Upload to Replit: https://replit.com
2. Select Python and upload project files
3. Run and get a shareable link instantly

---

Project files:
- [app.py](app.py)
- [README.md](README.md)

