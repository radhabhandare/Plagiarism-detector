from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)

class Report(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    filename1 = db.Column(db.String(200))
    filename2 = db.Column(db.String(200))
    file_path1 = db.Column(db.String(300))
    file_path2 = db.Column(db.String(300))
    similarity_rk = db.Column(db.Float)
    similarity_ng = db.Column(db.Float)
    similarity_cs = db.Column(db.Float)
    time_rk = db.Column(db.Float)
    time_ng = db.Column(db.Float)
    time_cs = db.Column(db.Float)
    mem_rk = db.Column(db.Float)
    mem_ng = db.Column(db.Float)
    mem_cs = db.Column(db.Float)
    score_rk = db.Column(db.Float)
    score_ng = db.Column(db.Float)
    score_cs = db.Column(db.Float)
    details = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
