from app.extensions import db
from datetime import datetime

class Log(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    target_id = db.Column(db.Integer)
    status = db.Column(db.Boolean)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)