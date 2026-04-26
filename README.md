# 🌍 WanderIndia — Travel & Tourism Website

A **Travel and Tourism Website** built using **Python (Flask)** as a Mini Project for the 6th Semester — Programming in Python.

---

## 📌 Features

- 🏠 **Home Page** — Hero section, featured destinations & packages
- 🗺️ **Destinations** — Browse 6 popular Indian destinations with details
- 📦 **Tour Packages** — View all-inclusive packages with pricing
- 📅 **Booking Form** — Book a trip; data saved to SQLite database
- 📬 **Contact Page** — Inquiry form with flash confirmation

---

## 🛠️ Tech Stack

| Layer      | Technology               |
|------------|--------------------------|
| Backend    | Python 3.x, Flask        |
| Frontend   | HTML5, CSS3, Bootstrap 5 |
| Templating | Jinja2                   |
| Database   | SQLite (SQLAlchemy ORM)  |

---

## 🚀 How to Run

```bash
# 1. Clone the repository
git clone https://github.com/your-repo-link
cd travel-tourism

# 2. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the application
python app.py
```

Open your browser and visit: **http://127.0.0.1:5000**

---

## 📁 Project Structure

```
travel-tourism/
├── app.py              ← Flask routes & app logic
├── models.py           ← SQLAlchemy database models
├── requirements.txt    ← Python dependencies
├── templates/          ← HTML pages (Jinja2)
│   ├── base.html
│   ├── index.html
│   ├── destinations.html
│   ├── packages.html
│   ├── booking.html
│   └── contact.html
└── static/
    ├── css/style.css
    ├── js/main.js
    └── images/
```

---

## 👨‍🎓 Project Info

- **Subject:** Programming in Python
- **Semester:** 6th Semester
- **Mini Project**
