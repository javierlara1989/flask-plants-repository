# Flask Server with Hexagonal Architecture

A Flask server built using hexagonal architecture (ports and adapters) that responds with "Hello World!" at the `/hello` route and provides CRUD operations for a Plant model using SQLite database.

## Architecture Overview

This project follows hexagonal architecture principles with the following layers:

### Domain Layer (`src/domain/`)
- **Models**: Core business entities (Plant)
- **Repositories**: Abstract interfaces for data access

### Application Layer (`src/application/`)
- **Services**: Business logic and use cases

### Infrastructure Layer (`src/infrastructure/`)
- **Database**: SQLAlchemy models and database configuration
- **Repositories**: Concrete implementations of repository interfaces

### Interfaces Layer (`src/interfaces/`)
- **Controllers**: HTTP request handlers
- **Routes**: URL routing configuration

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Execution

To run the server:
```bash
python app.py
```

The server will run at `http://localhost:5000`

## Usage

### Basic Route
- Access `http://localhost:5000/hello` to see the "Hello World!" message

### Plant CRUD Operations

#### Create a Plant (POST /plants)
```bash
curl -X POST http://localhost:5000/plants \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Monstera",
    "water_level": 75.5,
    "humidity_level": 60.0,
    "light_level": 80.0,
    "last_time_watered": "2024-01-15"
  }'
```

#### Get All Plants (GET /plants)
```bash
curl http://localhost:5000/plants
```

#### Get Plant by ID (GET /plants/{id})
```bash
curl http://localhost:5000/plants/1
```

#### Update Plant (PUT /plants/{id})
```bash
curl -X PUT http://localhost:5000/plants/1 \
  -H "Content-Type: application/json" \
  -d '{
    "water_level": 85.0,
    "last_time_watered": "2024-01-16"
  }'
```

#### Delete Plant (DELETE /plants/{id})
```bash
curl -X DELETE http://localhost:5000/plants/1
```

## Plant Model Fields

- `id`: Primary key (auto-generated)
- `name`: Plant name (required)
- `water_level`: Water level as float (required, 0-100)
- `humidity_level`: Humidity level as float (required, 0-100)
- `light_level`: Light level as float (required, 0-100)
- `last_time_watered`: Date when last watered (optional, YYYY-MM-DD format)
- `created_at`: Creation timestamp (auto-generated)
- `updated_at`: Last update timestamp (auto-updated)
- `deleted_at`: Soft delete timestamp (null if not deleted)

## Project Structure

```
src/
├── domain/                 # Domain layer
│   ├── models/            # Business entities
│   │   └── plant.py       # Plant domain model
│   └── repositories/      # Repository interfaces
│       └── plant_repository.py
├── application/           # Application layer
│   └── services/         # Business logic
│       └── plant_service.py
├── infrastructure/        # Infrastructure layer
│   ├── database/         # Database configuration
│   │   ├── database.py
│   │   └── models/       # SQLAlchemy models
│   │       └── plant_model.py
│   └── repositories/     # Repository implementations
│       └── sqlalchemy_plant_repository.py
└── interfaces/           # Interfaces layer
    ├── controllers/      # HTTP controllers
    │   └── plant_controller.py
    └── routes/          # Route definitions
        └── plant_routes.py
```

## Benefits of Hexagonal Architecture

- **Separation of Concerns**: Business logic is separated from infrastructure
- **Testability**: Easy to unit test business logic in isolation
- **Flexibility**: Easy to swap implementations (e.g., different databases)
- **Maintainability**: Clear boundaries between layers
- **Dependency Inversion**: High-level modules don't depend on low-level modules
