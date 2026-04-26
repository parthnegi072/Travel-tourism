from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Booking(db.Model):
    __tablename__ = "bookings"

    id           = db.Column(db.Integer, primary_key=True)
    name         = db.Column(db.String(100), nullable=False)
    email        = db.Column(db.String(120), nullable=False)
    phone        = db.Column(db.String(15),  nullable=False)
    destination  = db.Column(db.String(100), nullable=False)
    package      = db.Column(db.String(100), nullable=True)
    travel_date  = db.Column(db.String(20),  nullable=False)
    guests       = db.Column(db.Integer,     default=1)
    booked_on    = db.Column(db.DateTime,    default=datetime.utcnow)

    def __repr__(self):
        return f"<Booking {self.name} → {self.destination}>"
