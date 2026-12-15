from flask import Flask, Response, render_template, request

app = Flask(__name__)

SEO_DATA = {
    "reels": {
        "title": "Photo to Video & Reels Maker Online Free (With Music) | QuickReel Maker",
        "description": "Turn your photos into smooth Instagram Reels, YouTube Shorts, and HD videos online for free with zoom animations, text overlay, and music.",
        "h1": "Photo to Video & Reels Maker",
        "subtitle": "Apni photos, text aur music se turant Instagram Reels aur YouTube Shorts video banayein.",
        "default_ratio": "9:16",
    },
    "status": {
        "title": "WhatsApp Status & Birthday Video Maker Online Free | QuickReel Maker",
        "description": "Create WhatsApp Status, Shayari, and Birthday videos from photos with custom captions and background music without watermark.",
        "h1": "WhatsApp Status & Birthday Video Maker",
        "subtitle": "Photos par shayari ya birthday wishes likh kar bina watermark ke status video banayein.",
        "default_ratio": "9:16",
    },
    "slideshow": {
        "title": "Free Online Photo Slideshow Maker With Music | QuickReel Maker",
        "description": "Combine multiple photos into a smooth widescreen (16:9) video slideshow directly in your browser. Fast, private, and no signup required.",
        "h1": "Online Photo Slideshow Maker",
        "subtitle": "Photos ko smooth zoom aur transitions ke saath 16:9 video slideshow mein badlein.",
        "default_ratio": "16:9",
    },
}

LEGAL_META = {
    "about": ("About Us | QuickReel Maker", "Learn about QuickReel Maker and our free browser-based photo-to-video tools."),
    "contact": ("Contact Us | QuickReel Maker", "Contact the QuickReel Maker team for feedback or support."),
    "privacy": ("Privacy Policy | QuickReel Maker", "Read how QuickReel Maker processes videos privately inside your browser."),
    "terms": ("Terms and Conditions | QuickReel Maker", "Terms of use for QuickReel Maker free online video creation tools."),
}


@app.route("/")
@app.route("/photo-to-video")
def reels_page():
    return render_template("index.html", page_mode="tool", active_tab="reels", seo=SEO_DATA["reels"])


@app.route("/status-maker")
def status_page():
    return render_template("index.html", page_mode="tool", active_tab="status", seo=SEO_DATA["status"])


@app.route("/slideshow-maker")
def slideshow_page():
    return render_template("index.html", page_mode="tool", active_tab="slideshow", seo=SEO_DATA["slideshow"])


@app.route("/about")
def about_page():
    title, desc = LEGAL_META["about"]
    return render_template("index.html", page_mode="info", info_page="about", seo={"title": title, "description": desc})


@app.route("/contact")
def contact_page():
    title, desc = LEGAL_META["contact"]
    return render_template("index.html", page_mode="info", info_page="contact", seo={"title": title, "description": desc})


@app.route("/privacy-policy")
def privacy_page():
    title, desc = LEGAL_META["privacy"]
    return render_template("index.html", page_mode="info", info_page="privacy", seo={"title": title, "description": desc})


@app.route("/terms")
def terms_page():
    title, desc = LEGAL_META["terms"]
    return render_template("index.html", page_mode="info", info_page="terms", seo={"title": title, "description": desc})


@app.route("/robots.txt")
def robots_txt():
    base = request.url_root.rstrip("/")
    content = f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n"
    return Response(content, mimetype="text/plain")


@app.route("/sitemap.xml")
def sitemap_xml():
    base = request.url_root.rstrip("/")
    pages = [
        "/",
        "/photo-to-video",
        "/status-maker",
        "/slideshow-maker",
        "/about",
        "/contact",
        "/privacy-policy",
        "/terms",
    ]
    urls = "".join(f"<url><loc>{base}{p}</loc></url>" for p in pages)
    xml = f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>'
    return Response(xml, mimetype="application/xml")


if __name__ == "__main__":
    app.run(debug=True)