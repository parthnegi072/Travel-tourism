from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Booking
import os

app = Flask(__name__)
app.secret_key = "travel_tourism_secret_key"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database/tourism.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

# ── Destination Data ──────────────────────────────────────────────────────────
destinations = [
    {"id": 1, "name": "Manali", "state": "Himachal Pradesh", "image": "manali.jpg",
     "description": "A breathtaking hill station nestled in the Himalayas, famous for snow, adventure sports, and scenic valleys.",
     "rating": 4.8, "best_time": "Oct – Feb"},
    {"id": 2, "name": "Goa", "state": "Goa", "image": "goa.jpg",
     "description": "India's beach paradise with golden sands, vibrant nightlife, Portuguese heritage, and water sports.",
     "rating": 4.7, "best_time": "Nov – Mar"},
    {"id": 3, "name": "Jaipur", "state": "Rajasthan", "image": "jaipur.jpg",
     "description": "The Pink City, home to magnificent forts, royal palaces, colourful bazaars, and rich Rajputana culture.",
     "rating": 4.6, "best_time": "Oct – Mar"},
    {"id": 4, "name": "Kerala", "state": "Kerala", "image": "kerala.jpg",
     "description": "God's Own Country — famous for its serene backwaters, lush tea gardens, Ayurveda, and wildlife.",
     "rating": 4.9, "best_time": "Sep – Mar"},
    {"id": 5, "name": "Agra", "state": "Uttar Pradesh", "image": "agra.jpg",
     "description": "Home to the iconic Taj Mahal, a UNESCO World Heritage Site and one of the Seven Wonders of the World.",
     "rating": 4.5, "best_time": "Oct – Mar"},
    {"id": 6, "name": "Darjeeling", "state": "West Bengal", "image": "darjeeling.jpg",
     "description": "The Queen of Hills — renowned for its tea estates, toy train, Tiger Hill sunrise, and Himalayan views.",
     "rating": 4.7, "best_time": "Mar – May"},
]

# ── Package Data ──────────────────────────────────────────────────────────────
packages = [
    {"id": 1, "title": "Manali Snow Adventure",     "destination": "Manali",     "duration": "5 Days / 4 Nights", "price": 12999, "includes": ["Hotel Stay", "Breakfast & Dinner", "Sightseeing", "Snow Activities"]},
    {"id": 2, "title": "Goa Beach Holiday",          "destination": "Goa",        "duration": "4 Days / 3 Nights", "price": 9999,  "includes": ["Resort Stay", "Breakfast", "Airport Transfer", "Water Sports"]},
    {"id": 3, "title": "Rajasthan Royal Tour",       "destination": "Jaipur",     "duration": "6 Days / 5 Nights", "price": 15999, "includes": ["Heritage Hotel", "All Meals", "City Tour", "Camel Safari"]},
    {"id": 4, "title": "Kerala Backwater Retreat",   "destination": "Kerala",     "duration": "5 Days / 4 Nights", "price": 13999, "includes": ["Houseboat Stay", "All Meals", "Ayurveda Spa", "Village Tour"]},
    {"id": 5, "title": "Taj Mahal Express",          "destination": "Agra",       "duration": "2 Days / 1 Night",  "price": 5999,  "includes": ["Hotel Stay", "Breakfast", "Taj Entry", "Guide"]},
    {"id": 6, "title": "Darjeeling Tea Trail",       "destination": "Darjeeling", "duration": "4 Days / 3 Nights", "price": 10999, "includes": ["Hotel Stay", "Breakfast", "Tea Garden Tour", "Toy Train Ride"]},
]

# ── Routes ────────────────────────────────────────────────────────────────────

@app.route("/")
def home():
    return render_template("index.html", destinations=destinations[:3], packages=packages[:3])

@app.route("/destinations")
def dest_page():
    return render_template("destinations.html", destinations=destinations)

@app.route("/packages")
def packages_page():
    return render_template("packages.html", packages=packages)

@app.route("/booking", methods=["GET", "POST"])
def booking():
    if request.method == "POST":
        name     = request.form.get("name", "").strip()
        email    = request.form.get("email", "").strip()
        phone    = request.form.get("phone", "").strip()
        dest     = request.form.get("destination", "").strip()
        pkg      = request.form.get("package", "").strip()
        travel   = request.form.get("travel_date", "").strip()
        guests   = request.form.get("guests", "1").strip()

        if not all([name, email, phone, dest, travel]):
            flash("Please fill in all required fields.", "danger")
            return redirect(url_for("booking"))

        new_booking = Booking(
            name=name, email=email, phone=phone,
            destination=dest, package=pkg,
            travel_date=travel, guests=int(guests)
        )
        db.session.add(new_booking)
        db.session.commit()
        flash(f"Booking confirmed! Thank you, {name}. We will contact you soon.", "success")
        return redirect(url_for("booking"))

    return render_template("booking.html", destinations=destinations, packages=packages)

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        flash("Thank you for reaching out! We will get back to you within 24 hours.", "success")
        return redirect(url_for("contact"))
    return render_template("contact.html")

# ── Init DB & Run ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
