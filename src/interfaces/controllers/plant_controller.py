from flask import request, jsonify
from src.application.services.plant_service import PlantService

class PlantController:
    """Controller for handling plant-related HTTP requests"""
    
    def __init__(self, plant_service: PlantService):
        self.plant_service = plant_service
    
    def create_plant(self):
        """Handle POST /plants request"""
        try:
            data = request.get_json()
            if not data:
                return jsonify({'error': 'No data provided'}), 400
            
            # Validate required fields
            required_fields = ['name', 'water_level', 'humidity_level', 'light_level']
            for field in required_fields:
                if field not in data:
                    return jsonify({'error': f'Missing required field: {field}'}), 400
            
            # Create plant using service
            plant = self.plant_service.create_plant(
                name=data['name'],
                water_level=float(data['water_level']),
                humidity_level=float(data['humidity_level']),
                light_level=float(data['light_level']),
                last_time_watered=data.get('last_time_watered')
            )
            
            return jsonify(plant.to_dict()), 201
            
        except ValueError as e:
            return jsonify({'error': str(e)}), 400
        except Exception as e:
            return jsonify({'error': 'Internal server error'}), 500
    
    def get_all_plants(self):
        """Handle GET /plants request"""
        try:
            plants = self.plant_service.get_all_plants()
            return jsonify([plant.to_dict() for plant in plants]), 200
        except Exception as e:
            return jsonify({'error': 'Internal server error'}), 500
    
    def get_plant_by_id(self, plant_id: int):
        """Handle GET /plants/{id} request"""
        try:
            plant = self.plant_service.get_plant_by_id(plant_id)
            if not plant:
                return jsonify({'error': 'Plant not found'}), 404
            
            return jsonify(plant.to_dict()), 200
        except ValueError as e:
            return jsonify({'error': str(e)}), 400
        except Exception as e:
            return jsonify({'error': 'Internal server error'}), 500
    
    def update_plant(self, plant_id: int):
        """Handle PUT /plants/{id} request"""
        try:
            data = request.get_json()
            if not data:
                return jsonify({'error': 'No data provided'}), 400
            
            # Update plant using service
            plant = self.plant_service.update_plant(plant_id, **data)
            if not plant:
                return jsonify({'error': 'Plant not found'}), 404
            
            return jsonify(plant.to_dict()), 200
            
        except ValueError as e:
            return jsonify({'error': str(e)}), 400
        except Exception as e:
            return jsonify({'error': 'Internal server error'}), 500
    
    def delete_plant(self, plant_id: int):
        """Handle DELETE /plants/{id} request"""
        try:
            success = self.plant_service.delete_plant(plant_id)
            if not success:
                return jsonify({'error': 'Plant not found'}), 404
            
            return jsonify({'message': 'Plant deleted successfully'}), 200
            
        except ValueError as e:
            return jsonify({'error': str(e)}), 400
        except Exception as e:
            return jsonify({'error': 'Internal server error'}), 500
