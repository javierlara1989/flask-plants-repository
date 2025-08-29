from abc import ABC, abstractmethod
from typing import List, Optional
from src.domain.models.plant import Plant

class PlantRepository(ABC):
    """Repository interface for Plant domain"""
    
    @abstractmethod
    def save(self, plant: Plant) -> Plant:
        """Save a plant and return the saved plant with ID"""
        pass
    
    @abstractmethod
    def find_by_id(self, plant_id: int) -> Optional[Plant]:
        """Find a plant by ID"""
        pass
    
    @abstractmethod
    def find_all(self) -> List[Plant]:
        """Find all non-deleted plants"""
        pass
    
    @abstractmethod
    def update(self, plant: Plant) -> Plant:
        """Update an existing plant"""
        pass
    
    @abstractmethod
    def delete(self, plant_id: int) -> bool:
        """Soft delete a plant by ID"""
        pass
