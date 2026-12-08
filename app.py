from urllib.parse import urlparse
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# Sample pins loaded at startup so the grid is populated on first launch.
# Varying image heights highlight the masonry column layout.
SEED_PINS = [
    {
        "title": "Misty Pine Forest",
        "image_url": "https://picsum.photos/seed/pineforest/600/850",
        "description": "Early morning fog drifting through tall evergreens.",
    },
    {
        "title": "Minimalist Workspace",
        "image_url": "https://picsum.photos/seed/desksetup/600/450",
        "description": "Clean wooden desk with natural window light.",
    },
    {
        "title": "Coastal Cliffs",
        "image_url": "https://picsum.photos/seed/coastalcliff/600/780",
        "description": "Waves breaking below steep basalt cliffs at dusk.",
    },
    {
        "title": "Fresh Espresso Pour",
        "image_url": "https://picsum.photos/seed/espresso/600/600",
        "description": "",
    },
    {
        "title": "Alpine Cabin",
        "image_url": "https://picsum.photos/seed/alpinecabin/600/900",
        "description": "A quiet timber cabin framed by snow-dusted peaks.",
    },
    {
        "title": "Ceramic Bowls",
        "image_url": "https://picsum.photos/seed/ceramics/600/500",
        "description": "Handmade stoneware glazed in warm earth tones.",
    },
    {
        "title": "Sunlit Greenhouse",
        "image_url": "https://picsum.photos/seed/greenhouse/600/820",
        "description": "Rows of ferns and terracotta pots inside a glass house.",
    },
    {
        "title": "Golden Hour Street",
        "image_url": "https://picsum.photos/seed/oldstreet/600/520",
        "description": "",
    },
]

# In-memory store: resets to SEED_PINS whenever the app process restarts.
pins = [pin.copy() for pin in SEED_PINS]


def is_valid_http_url(value: str) -> bool:
    """Allow only absolute http/https URLs so image links are safe and valid."""
    parsed = urlparse(value)
    return parsed.scheme in ("http", "https") and bool(parsed.netloc)


@app.route("/")
def index():
    return render_template("index.html", pins=pins)


@app.route("/add", methods=["GET", "POST"])
def add_pin():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        image_url = request.form.get("image_url", "").strip()
        description = request.form.get("description", "").strip()

        if not title:
            return render_template(
                "add_pin.html",
                error="Please enter a title for your pin.",
                title=title,
                image_url=image_url,
                description=description,
            ), 400

        if not is_valid_http_url(image_url):
            return render_template(
                "add_pin.html",
                error="Please enter a valid image URL starting with http:// or https://.",
                title=title,
                image_url=image_url,
                description=description,
            ), 400

        # Insert at index 0 so newly added pins appear first on the grid.
        pins.insert(
            0,
            {
                "title": title,
                "image_url": image_url,
                "description": description,
            },
        )
        # Redirect after POST to prevent duplicate submissions on page refresh.
        return redirect(url_for("index"))

    return render_template("add_pin.html")


if __name__ == "__main__":
    app.run(debug=True)
