import os

from flask import Flask
from src.infrastructure.database.database import init_database
from src.infrastructure.repositories.sqlalchemy_plant_repository import SQLAlchemyPlantRepository
from src.application.services.plant_service import PlantService
from src.interfaces.controllers.plant_controller import PlantController
from src.interfaces.routes.plant_routes import create_plant_routes

def create_app():
    """Application factory pattern"""
    app = Flask(__name__)
    
    # Initialize database
    init_database(app)
    
    # Dependency injection setup
    plant_repository = SQLAlchemyPlantRepository()
    plant_service = PlantService(plant_repository)
    plant_controller = PlantController(plant_service)
    
    # Register routes
    plant_bp = create_plant_routes(plant_controller)
    app.register_blueprint(plant_bp)
    
    # Basic route
    @app.route('/hello')
    def hello_world():
        return 'Hello World!'
    
    return app

app = create_app()

if __name__ == '__main__':
    # Werkzeug's debugger allows remote code execution: keep it off unless explicitly enabled.
    app.run(debug=os.environ.get('FLASK_DEBUG') == '1', host='0.0.0.0', port=5000)
