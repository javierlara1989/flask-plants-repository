from typing import List, Optional
from src.domain.models.plant import Plant
from src.domain.repositories.plant_repository import PlantRepository
from src.infrastructure.database.models.plant_model import PlantModel, db

class SQLAlchemyPlantRepository(PlantRepository):
    """SQLAlchemy implementation of PlantRepository"""
    
    def save(self, plant: Plant) -> Plant:
        """Save a plant and return the saved plant with ID"""
        plant_model = PlantModel(
            name=plant.name,
            water_level=plant.water_level,
            humidity_level=plant.humidity_level,
            light_level=plant.light_level,
            last_time_watered=plant.last_time_watered,
            created_at=plant.created_at,
            updated_at=plant.updated_at,
            deleted_at=plant.deleted_at
        )
        
        db.session.add(plant_model)
        db.session.commit()
        
        # Return domain object with ID
        plant.id = plant_model.id
        return plant
    
    def find_by_id(self, plant_id: int) -> Optional[Plant]:
        """Find a plant by ID"""
        plant_model = PlantModel.query.get(plant_id)
        if not plant_model:
            return None
        
        return self._to_domain(plant_model)
    
    def find_all(self) -> List[Plant]:
        """Find all non-deleted plants"""
        plant_models = PlantModel.query.filter_by(deleted_at=None).all()
        return [self._to_domain(plant_model) for plant_model in plant_models]
    
    def update(self, plant: Plant) -> Plant:
        """Update an existing plant"""
        plant_model = PlantModel.query.get(plant.id)
        if not plant_model:
            raise ValueError(f"Plant with ID {plant.id} not found")
        
        # Update fields
        plant_model.name = plant.name
        plant_model.water_level = plant.water_level
        plant_model.humidity_level = plant.humidity_level
        plant_model.light_level = plant.light_level
        plant_model.last_time_watered = plant.last_time_watered
        plant_model.updated_at = plant.updated_at
        plant_model.deleted_at = plant.deleted_at
        
        db.session.commit()
        return plant
    
    def delete(self, plant_id: int) -> bool:
        """Soft delete a plant by ID"""
        plant_model = PlantModel.query.get(plant_id)
        if not plant_model:
            return False
        
        plant_model.deleted_at = plant.updated_at
        db.session.commit()
        return True
    
    def _to_domain(self, plant_model: PlantModel) -> Plant:
        """Convert SQLAlchemy model to domain object"""
        return Plant(
            id=plant_model.id,
            name=plant_model.name,
            water_level=plant_model.water_level,
            humidity_level=plant_model.humidity_level,
            light_level=plant_model.light_level,
            last_time_watered=plant_model.last_time_watered,
            created_at=plant_model.created_at,
            updated_at=plant_model.updated_at,
            deleted_at=plant_model.deleted_at
        )
