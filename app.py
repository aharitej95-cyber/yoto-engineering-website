# -*- coding: utf-8 -*-
"""
app.py
======
Flask application for the YOTO Engineering Solutions corporate website.

Features
--------
* 11 content pages rendered from a single content module (content.py)
* Working contact form persisted to a SQLite database
* SEO endpoints: dynamic sitemap.xml and robots.txt
* Per-page meta titles, descriptions, keywords and Open Graph tags
* Production-ready structure (app factory, config, blueprint-free simplicity)

Run locally:
    python app.py
Then open http://localhost:5000
"""

import os
import re
import sqlite3
from datetime import datetime, timezone

from flask import (
    Flask, render_template, request, redirect, url_for,
    flash, g, Response, abort,
)

import content as C

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "database", "company.db")
SITE_URL = os.environ.get("SITE_URL", "http://localhost:5000")

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "yoto-dev-secret-change-me")
app.config["DB_PATH"] = DB_PATH

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


# ---------------------------------------------------------------------------
# Database helpers
# ---------------------------------------------------------------------------
def get_db():
    """Return a per-request SQLite connection."""
    if "db" not in g:
        g.db = sqlite3.connect(app.config["DB_PATH"])
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(exc):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Create the database and tables if they do not yet exist."""
    os.makedirs(os.path.dirname(app.config["DB_PATH"]), exist_ok=True)
    con = sqlite3.connect(app.config["DB_PATH"])
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS contact_submissions (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            name      TEXT    NOT NULL,
            company   TEXT,
            email     TEXT    NOT NULL,
            phone     TEXT,
            message   TEXT    NOT NULL,
            created_at TEXT   NOT NULL
        )
        """
    )
    con.commit()
    con.close()


# ---------------------------------------------------------------------------
# Template context — available to every template
# ---------------------------------------------------------------------------
@app.context_processor
def inject_globals():
    return {
        "company": C.COMPANY,
        "nav": C.NAV,
        "year": datetime.now().year,
        "site_url": SITE_URL,
        "offices": C.OFFICES,
    }


def page_seo(key):
    """Return the SEO dict for a page, falling back to the home defaults."""
    return C.SEO.get(key, C.SEO["home"])


# ---------------------------------------------------------------------------
# Content pages
# ---------------------------------------------------------------------------
@app.route("/")
def home():
    return render_template(
        "home.html", seo=page_seo("home"), active="home",
        stats=C.STATS, verticals=C.VERTICALS, value_props=C.VALUE_PROPS,
        products=C.PRODUCTS[:6], services=C.SERVICES[:4],
        industries=C.INDUSTRIES, timeline=C.TIMELINE,
        testimonials=C.TESTIMONIALS, locations=C.LOCATIONS,
    )


@app.route("/about")
def about():
    return render_template(
        "about.html", seo=page_seo("about"), active="about",
        stats=C.STATS, verticals=C.VERTICALS, timeline=C.TIMELINE,
        value_props=C.VALUE_PROPS, mission=C.MISSION,
        quality_policy=C.QUALITY_POLICY, locations=C.LOCATIONS,
        team=C.TEAM, capacity=C.CAPACITY,
    )


@app.route("/products")
def products():
    return render_template(
        "products.html", seo=page_seo("products"), active="products",
        products=C.PRODUCTS,
    )


@app.route("/services")
def services():
    return render_template(
        "services.html", seo=page_seo("services"), active="services",
        services=C.SERVICES, npd_process=C.NPD_PROCESS,
    )


@app.route("/industries")
def industries():
    return render_template(
        "industries.html", seo=page_seo("industries"), active="industries",
        industries=C.INDUSTRIES,
    )


@app.route("/infrastructure")
def infrastructure():
    return render_template(
        "infrastructure.html", seo=page_seo("infrastructure"),
        active="infrastructure", plant_stats=C.PLANT_STATS,
        eq_inhouse=C.EQUIPMENT_INHOUSE, eq_supplier=C.EQUIPMENT_SUPPLIER,
        eq_summary=C.EQUIPMENT_SUMMARY, machine_gallery=C.MACHINE_GALLERY,
        assembly_infra=C.ASSEMBLY_INFRA, capacity=C.CAPACITY,
    )


@app.route("/quality")
def quality():
    return render_template(
        "quality.html", seo=page_seo("quality"), active="quality",
        qa_equipment=C.QA_EQUIPMENT, qa_system=C.QA_SYSTEM,
        delivery_lanes=C.DELIVERY_LANES, incoterms=C.INCOTERMS,
        fastquote=C.FASTQUOTE, certifications=C.CERTIFICATIONS,
    )


@app.route("/certifications")
def certifications():
    return render_template(
        "certifications.html", seo=page_seo("certifications"),
        active="certifications", certifications=C.CERTIFICATIONS,
        qa_system=C.QA_SYSTEM,
    )


@app.route("/gallery")
def gallery():
    return render_template(
        "gallery.html", seo=page_seo("gallery"), active="gallery",
        gallery=C.GALLERY,
    )


@app.route("/careers")
def careers():
    return render_template(
        "careers.html", seo=page_seo("careers"), active="careers",
        values=C.CAREERS_VALUES, openings=C.OPENINGS,
    )


# ---------------------------------------------------------------------------
# Contact form (GET shows form, POST stores submission)
# ---------------------------------------------------------------------------
@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = (request.form.get("name") or "").strip()
        company = (request.form.get("company") or "").strip()
        email = (request.form.get("email") or "").strip()
        phone = (request.form.get("phone") or "").strip()
        message = (request.form.get("message") or "").strip()

        errors = []
        if len(name) < 2:
            errors.append("Please enter your name.")
        if not EMAIL_RE.match(email):
            errors.append("Please enter a valid email address.")
        if len(message) < 10:
            errors.append("Please enter a message of at least 10 characters.")

        if errors:
            for e in errors:
                flash(e, "error")
            # Re-render with the submitted values preserved
            return render_template(
                "contact.html", seo=page_seo("contact"), active="contact",
                form=request.form, team=C.TEAM,
            )

        db = get_db()
        db.execute(
            """INSERT INTO contact_submissions
               (name, company, email, phone, message, created_at)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (name, company, email, phone, message,
             datetime.now(timezone.utc).isoformat()),
        )
        db.commit()
        flash("Thank you — your message has been received. "
              "Our team will be in touch shortly.", "success")
        return redirect(url_for("contact"))

    return render_template(
        "contact.html", seo=page_seo("contact"), active="contact",
        form={}, team=C.TEAM,
    )


# ---------------------------------------------------------------------------
# SEO endpoints
# ---------------------------------------------------------------------------
@app.route("/sitemap.xml")
def sitemap():
    pages = [ep for _, ep in C.NAV]
    today = datetime.now().strftime("%Y-%m-%d")
    urls = []
    for ep in pages:
        loc = SITE_URL.rstrip("/") + url_for(ep)
        priority = "1.0" if ep == "home" else "0.8"
        urls.append(
            f"  <url>\n    <loc>{loc}</loc>\n"
            f"    <lastmod>{today}</lastmod>\n"
            f"    <changefreq>monthly</changefreq>\n"
            f"    <priority>{priority}</priority>\n  </url>"
        )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls) + "\n</urlset>\n"
    )
    return Response(xml, mimetype="application/xml")


@app.route("/robots.txt")
def robots():
    txt = (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /admin\n\n"
        f"Sitemap: {SITE_URL.rstrip('/')}/sitemap.xml\n"
    )
    return Response(txt, mimetype="text/plain")


# ---------------------------------------------------------------------------
# Error handlers
# ---------------------------------------------------------------------------
@app.errorhandler(404)
def not_found(e):
    return render_template("404.html", seo=page_seo("home"), active=""), 404


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
# Initialise the database when the module is imported (works under gunicorn too)
init_db()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "1") == "1"
    app.run(host="0.0.0.0", port=port, debug=debug)
