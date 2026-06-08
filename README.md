# YOTO Engineering Solutions — Corporate Website

A complete, production-ready corporate website for **YOTO Engineering Solutions**, a precision components manufacturer. Built with **Flask + SQLite** on the backend and **HTML5 / CSS3 / Bootstrap 5 / JavaScript** on the frontend. All content is extracted from the company presentation and centralised in a single editable module.

---

## 1. Quick Start

```bash
# 1. (Recommended) create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. install dependencies
pip install -r requirements.txt

# 3. run the development server
python app.py
```

Then open: **http://localhost:5000**

The SQLite database (`database/company.db`) and its `contact_submissions` table are created automatically on first run — no manual setup required.

---

## 2. Architecture

```
                         ┌─────────────────────────────┐
                         │          Browser            │
                         │  HTML5 · Bootstrap 5 · JS   │
                         │  Saira + Hanken Grotesk     │
                         └──────────────┬──────────────┘
                                        │  HTTP (GET / POST)
                                        ▼
                ┌───────────────────────────────────────────────┐
                │              Flask Application (app.py)         │
                │                                                 │
                │  Routing  ──►  11 page routes + sitemap/robots  │
                │  Rendering ─►  Jinja2 templates (base + pages)  │
                │  Context  ──►  inject_globals() company/nav/... │
                │  Forms    ──►  /contact GET shows · POST stores │
                │  SEO      ──►  per-page meta + OG + JSON-LD      │
                └───────────────┬───────────────────┬─────────────┘
                                │                   │
                  reads content │                   │ reads/writes
                                ▼                   ▼
                   ┌─────────────────────┐   ┌──────────────────────┐
                   │     content.py      │   │   SQLite database    │
                   │ single source of    │   │  database/company.db │
                   │ truth for all copy  │   │  contact_submissions │
                   └─────────────────────┘   └──────────────────────┘
```

**Design principle:** templates contain *layout only*; every piece of editorial copy lives in `content.py`. Update the site by editing that one file — no template surgery needed.

---

## 3. Folder Structure

```
yoto_website/
├── app.py                  # Flask app: routing, DB, contact form, SEO endpoints
├── content.py              # Single source of truth for all site content
├── requirements.txt        # Python dependencies
├── Dockerfile              # Container build
├── .dockerignore
├── .gitignore
├── Procfile                # Heroku / Railway process definition
├── render.yaml             # Render blueprint
├── runtime.txt             # Python version pin
├── README.md               # This file
│
├── database/
│   └── company.db          # SQLite DB (auto-created on first run)
│
├── static/
│   ├── css/
│   │   └── style.css        # Full custom design system (~600 lines)
│   ├── js/
│   │   └── script.js        # Header, mobile nav, scroll-reveal, counters,
│   │                        # testimonial carousel, gallery lightbox
│   └── images/
│       ├── logo.png, logo-banner.png
│       ├── products/        # Product card imagery
│       ├── gallery/         # Gallery masonry images
│       ├── facility/        # Machines, floor, measurement, assembly
│       ├── team/            # (reserved)
│       └── certs/           # ISO certificate
│
└── templates/
    ├── base.html            # Master layout: head/SEO, header, footer, scripts
    ├── _macros.html         # Reusable macros: icon, feature_card, product_card, page_hero
    ├── home.html
    ├── about.html
    ├── products.html
    ├── services.html
    ├── industries.html
    ├── infrastructure.html
    ├── quality.html
    ├── certifications.html
    ├── gallery.html
    ├── careers.html
    ├── contact.html
    └── 404.html
```

---

## 4. Pages

| Route | Page | Highlights |
|-------|------|-----------|
| `/` | Home | Hero, stat counters, products & services preview, value props, timeline, testimonials, CTA |
| `/about` | About Us | Snapshot, stats, mission/quality, journey timeline, capacity roadmap, locations, leadership |
| `/products` | Products | 9 product categories with spec lists, casting matrix, hard-turned callout |
| `/services` | Services | 8 capability cards, NPD 5-step process, assembly & testing |
| `/industries` | Industries Served | 8 sectors, cross-sector strengths |
| `/infrastructure` | Infrastructure | Plant stats, in-house & supplier equipment tables, machine gallery, capacity roadmap |
| `/quality` | Quality | Measurement backbone, QMS, FastQuote workflow, two-lane delivery, incoterms |
| `/certifications` | Certifications | ISO 9001 / TUV SUD certificate, QMS pillars |
| `/gallery` | Gallery | Masonry image grid with lightbox (keyboard + prev/next) |
| `/careers` | Careers | Values, current openings, apply CTA |
| `/contact` | Contact Us | Working form (stored in SQLite), office maps, key contacts |
| `/sitemap.xml` | — | Dynamically generated sitemap |
| `/robots.txt` | — | Crawler directives + sitemap reference |

---

## 5. Database Schema

`database/company.db` → table **`contact_submissions`**

| Column | Type | Notes |
|--------|------|-------|
| `id` | INTEGER | Primary key, autoincrement |
| `name` | TEXT | Required |
| `company` | TEXT | Optional |
| `email` | TEXT | Required, validated |
| `phone` | TEXT | Optional |
| `message` | TEXT | Required (min 10 chars) |
| `created_at` | TEXT | UTC ISO-8601 timestamp |

Inspect submissions:

```bash
sqlite3 database/company.db "SELECT id, name, email, created_at FROM contact_submissions;"
```

---

## 6. Configuration (environment variables)

| Variable | Default | Purpose |
|----------|---------|---------|
| `SECRET_KEY` | `yoto-dev-secret-change-me` | Flask session/flash signing — **set a strong value in production** |
| `SITE_URL` | `http://localhost:5000` | Absolute base URL used in canonical tags, OG tags, sitemap |
| `PORT` | `5000` | Server port |
| `FLASK_DEBUG` | `1` | Set to `0` in production |

---

## 7. Deployment

### A. Local Windows

```bat
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Open http://localhost:5000

### B. Linux (production with gunicorn)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

export SECRET_KEY="change-this-to-a-long-random-string"
export SITE_URL="https://yourdomain.com"
export FLASK_DEBUG=0

gunicorn --bind 0.0.0.0:5000 --workers 3 --timeout 120 app:app
```
Put Nginx in front as a reverse proxy for TLS and static file caching.

### C. Docker

```bash
# build
docker build -t yoto-website .

# run
docker run -d -p 5000:5000 \
  -e SECRET_KEY="change-this" \
  -e SITE_URL="https://yourdomain.com" \
  -e FLASK_DEBUG=0 \
  --name yoto yoto-website
```
Open http://localhost:5000

To persist the database across container restarts, mount a volume:
```bash
docker run -d -p 5000:5000 -v $(pwd)/database:/app/database yoto-website
```

### D. Render

1. Push this project to a GitHub repository.
2. In Render, click **New → Blueprint** and point it at the repo. The included `render.yaml` is detected automatically.
   *Or* create a **Web Service** manually with:
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn --bind 0.0.0.0:$PORT --workers 3 --timeout 120 app:app`
3. Set `SECRET_KEY` (auto-generated by the blueprint) and `SITE_URL` (your Render URL).
4. Deploy. Note: Render's free tier has an ephemeral filesystem — attach a persistent disk mounted at `/app/database` if you need contact submissions to survive restarts.

### E. Railway

1. Push to GitHub and create a new project from the repo in Railway.
2. Railway detects Python and uses the included `Procfile`:
   `web: gunicorn --bind 0.0.0.0:$PORT --workers 3 --timeout 120 app:app`
3. Add variables `SECRET_KEY` and `SITE_URL` under the service **Variables** tab.
4. Deploy. Add a **Volume** mounted at `/app/database` for persistent submissions.

### F. AWS

**Option 1 — Elastic Beanstalk (simplest):**
```bash
pip install awsebcli
eb init -p python-3.12 yoto-website
eb create yoto-env
eb setenv SECRET_KEY=change-this SITE_URL=https://yourdomain.com FLASK_DEBUG=0
eb open
```
Elastic Beanstalk looks for a WSGI callable named `application` by default — either rename `app` to `application` in `app.py`, or add `application = app` at the bottom, or set the WSGIPath. The simplest path is to add this single line to the end of `app.py`:
```python
application = app
```

**Option 2 — EC2 + gunicorn + Nginx:** launch an instance, install Python, clone the repo, follow the **Linux** steps above, run gunicorn under `systemd`, and reverse-proxy with Nginx.

**Option 3 — ECS / Fargate:** build the image from the included `Dockerfile`, push to ECR, and run as a Fargate service behind an Application Load Balancer. Use EFS for `/app/database` persistence.

---

## 8. Testing Checklist

**Functionality**
- [ ] All 11 pages load (Home, About, Products, Services, Industries, Infrastructure, Quality, Certifications, Gallery, Careers, Contact)
- [ ] `/sitemap.xml` returns valid XML; `/robots.txt` returns text and references the sitemap
- [ ] Unknown URL returns the custom 404 page
- [ ] Contact form: valid submission shows success flash and stores a row in SQLite
- [ ] Contact form: invalid email / short message shows error flash and **re-populates** entered values
- [ ] Navigation active state highlights the current page
- [ ] Gallery lightbox opens, navigates with prev/next and arrow keys, and closes
- [ ] Stat counters animate when scrolled into view
- [ ] Testimonial carousel auto-rotates and responds to dots

**Responsive**
- [ ] Desktop (≥1100px) layout intact
- [ ] Tablet (~900px) grids reflow
- [ ] Mobile (≤560px) hamburger menu opens/closes; gallery collapses to one column; FastQuote stacks vertically

**SEO**
- [ ] Each page has a unique `<title>`, meta description and keywords
- [ ] Open Graph and Twitter tags present
- [ ] JSON-LD Organization schema present in `base.html`
- [ ] Canonical URL reflects `SITE_URL`

**Production**
- [ ] `SECRET_KEY` set to a strong value; `FLASK_DEBUG=0`
- [ ] Database directory writable / volume mounted
- [ ] Static assets served correctly (logo, images, CSS, JS)

Quick automated smoke test:
```bash
python -c "import app as a; c=a.app.test_client(); print({r: c.get(r).status_code for r in ['/','/about','/products','/services','/industries','/infrastructure','/quality','/certifications','/gallery','/careers','/contact','/sitemap.xml','/robots.txt']})"
```

---

## 9. Tech Stack

- **Backend:** Python 3.12, Flask 3.0
- **Database:** SQLite (standard library `sqlite3`)
- **Server:** gunicorn (production)
- **Frontend:** HTML5, CSS3, Bootstrap 5.3 (CDN), vanilla JavaScript
- **Fonts:** Saira (display) + Hanken Grotesk (body) via Google Fonts
- **Icons:** Lucide (CDN)

---

## 10. Editing Content

All copy, products, services, equipment, team, SEO metadata and navigation live in **`content.py`**. Edit values there and refresh — templates update automatically. To replace imagery, drop files into the matching `static/images/` subfolder and update the relevant path in `content.py`.

> **Note on data accuracy:** figures, equipment and addresses are taken from the source company presentation. The eight industry sectors are *representative* sectors derived from the deck. The contact phone number is a placeholder pending confirmation.
