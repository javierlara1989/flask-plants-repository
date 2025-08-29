from flask import Blueprint
from src.interfaces.controllers.plant_controller import PlantController

def create_plant_routes(plant_controller: PlantController) -> Blueprint:
    """Create and configure plant routes"""
    plant_bp = Blueprint('plants', __name__)
    
    # CRUD Routes for Plants
    @plant_bp.route('/plants', methods=['POST'])
    def create_plant():
        return plant_controller.create_plant()
    
    @plant_bp.route('/plants', methods=['GET'])
    def get_plants():
        return plant_controller.get_all_plants()
    
    @plant_bp.route('/plants/<int:plant_id>', methods=['GET'])
    def get_plant(plant_id):
        return plant_controller.get_plant_by_id(plant_id)
    
    @plant_bp.route('/plants/<int:plant_id>', methods=['PUT'])
    def update_plant(plant_id):
        return plant_controller.update_plant(plant_id)
    
    @plant_bp.route('/plants/<int:plant_id>', methods=['DELETE'])
    def delete_plant(plant_id):
        return plant_controller.delete_plant(plant_id)
    
    return plant_bp
