from datetime import datetime
from typing import Optional

class Plant:
    def __init__(
        self,
        name: str,
        water_level: float,
        humidity_level: float,
        light_level: float,
        last_time_watered: Optional[datetime] = None,
        id: Optional[int] = None,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
        deleted_at: Optional[datetime] = None
    ):
        self.id = id
        self.name = name
        self.water_level = water_level
        self.humidity_level = humidity_level
        self.light_level = light_level
        self.last_time_watered = last_time_watered
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()
        self.deleted_at = deleted_at
    
    def update_water_level(self, new_level: float) -> None:
        """Update water level and set last watered time"""
        self.water_level = new_level
        self.last_time_watered = datetime.utcnow()
        self.updated_at = datetime.utcnow()
    
    def update_humidity_level(self, new_level: float) -> None:
        """Update humidity level"""
        self.humidity_level = new_level
        self.updated_at = datetime.utcnow()
    
    def update_light_level(self, new_level: float) -> None:
        """Update light level"""
        self.light_level = new_level
        self.updated_at = datetime.utcnow()
    
    def update_name(self, new_name: str) -> None:
        """Update plant name"""
        self.name = new_name
        self.updated_at = datetime.utcnow()
    
    def soft_delete(self) -> None:
        """Soft delete the plant"""
        self.deleted_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
    
    def is_deleted(self) -> bool:
        """Check if plant is soft deleted"""
        return self.deleted_at is not None
    
    def to_dict(self) -> dict:
        """Convert plant to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'water_level': self.water_level,
            'humidity_level': self.humidity_level,
            'light_level': self.light_level,
            'last_time_watered': self.last_time_watered.isoformat() if self.last_time_watered else None,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'deleted_at': self.deleted_at.isoformat() if self.deleted_at else None
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Plant':
        """Create plant from dictionary"""
        return cls(
            id=data.get('id'),
            name=data['name'],
            water_level=float(data['water_level']),
            humidity_level=float(data['humidity_level']),
            light_level=float(data['light_level']),
            last_time_watered=datetime.fromisoformat(data['last_time_watered']) if data.get('last_time_watered') else None,
            created_at=datetime.fromisoformat(data['created_at']) if data.get('created_at') else None,
            updated_at=datetime.fromisoformat(data['updated_at']) if data.get('updated_at') else None,
            deleted_at=datetime.fromisoformat(data['deleted_at']) if data.get('deleted_at') else None
        )
