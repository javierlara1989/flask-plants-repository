from typing import List, Optional
from src.domain.models.plant import Plant
from src.domain.repositories.plant_repository import PlantRepository

class PlantService:
    """Application service for Plant domain operations"""
    
    def __init__(self, plant_repository: PlantRepository):
        self.plant_repository = plant_repository
    
    def create_plant(self, name: str, water_level: float, humidity_level: float, 
                    light_level: float, last_time_watered: Optional[str] = None) -> Plant:
        """Create a new plant"""
        from datetime import datetime
        
        # Validate input data
        if not name or name.strip() == "":
            raise ValueError("Plant name cannot be empty")
        
        if water_level < 0 or water_level > 100:
            raise ValueError("Water level must be between 0 and 100")
        
        if humidity_level < 0 or humidity_level > 100:
            raise ValueError("Humidity level must be between 0 and 100")
        
        if light_level < 0 or light_level > 100:
            raise ValueError("Light level must be between 0 and 100")
        
        # Parse last_time_watered if provided
        parsed_last_watered = None
        if last_time_watered:
            try:
                parsed_last_watered = datetime.strptime(last_time_watered, '%Y-%m-%d').date()
            except ValueError:
                raise ValueError("Invalid date format. Use YYYY-MM-DD")
        
        # Create plant domain object
        plant = Plant(
            name=name.strip(),
            water_level=water_level,
            humidity_level=humidity_level,
            light_level=light_level,
            last_time_watered=parsed_last_watered
        )
        
        # Save to repository
        return self.plant_repository.save(plant)
    
    def get_all_plants(self) -> List[Plant]:
        """Get all non-deleted plants"""
        return self.plant_repository.find_all()
    
    def get_plant_by_id(self, plant_id: int) -> Optional[Plant]:
        """Get a plant by ID"""
        if plant_id <= 0:
            raise ValueError("Plant ID must be a positive integer")
        
        plant = self.plant_repository.find_by_id(plant_id)
        if not plant or plant.is_deleted():
            return None
        
        return plant
    
    def update_plant(self, plant_id: int, **kwargs) -> Optional[Plant]:
        """Update a plant with provided fields"""
        if plant_id <= 0:
            raise ValueError("Plant ID must be a positive integer")
        
        plant = self.plant_repository.find_by_id(plant_id)
        if not plant or plant.is_deleted():
            return None
        
        # Update fields if provided
        if 'name' in kwargs:
            if not kwargs['name'] or kwargs['name'].strip() == "":
                raise ValueError("Plant name cannot be empty")
            plant.update_name(kwargs['name'].strip())
        
        if 'water_level' in kwargs:
            if kwargs['water_level'] < 0 or kwargs['water_level'] > 100:
                raise ValueError("Water level must be between 0 and 100")
            plant.update_water_level(kwargs['water_level'])
        
        if 'humidity_level' in kwargs:
            if kwargs['humidity_level'] < 0 or kwargs['humidity_level'] > 100:
                raise ValueError("Humidity level must be between 0 and 100")
            plant.update_humidity_level(kwargs['humidity_level'])
        
        if 'light_level' in kwargs:
            if kwargs['light_level'] < 0 or kwargs['light_level'] > 100:
                raise ValueError("Light level must be between 0 and 100")
            plant.update_light_level(kwargs['light_level'])
        
        if 'last_time_watered' in kwargs:
            from datetime import datetime
            try:
                parsed_date = datetime.strptime(kwargs['last_time_watered'], '%Y-%m-%d').date()
                plant.last_time_watered = parsed_date
                plant.updated_at = datetime.utcnow()
            except ValueError:
                raise ValueError("Invalid date format. Use YYYY-MM-DD")
        
        return self.plant_repository.update(plant)
    
    def delete_plant(self, plant_id: int) -> bool:
        """Soft delete a plant"""
        if plant_id <= 0:
            raise ValueError("Plant ID must be a positive integer")
        
        plant = self.plant_repository.find_by_id(plant_id)
        if not plant or plant.is_deleted():
            return False
        
        plant.soft_delete()
        self.plant_repository.update(plant)
        return True
