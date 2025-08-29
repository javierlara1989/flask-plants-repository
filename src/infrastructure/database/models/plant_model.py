from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class PlantModel(db.Model):
    """SQLAlchemy model for Plant entity"""
    __tablename__ = 'plants'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    water_level = db.Column(db.Float, nullable=False)
    humidity_level = db.Column(db.Float, nullable=False)
    light_level = db.Column(db.Float, nullable=False)
    last_time_watered = db.Column(db.Date, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    deleted_at = db.Column(db.DateTime, nullable=True)
