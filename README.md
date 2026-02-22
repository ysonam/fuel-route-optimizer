🚗 Fuel Route Optimization API

A Django-based backend API that calculates the optimal fuel stops along a driving route within the USA based on fuel prices and vehicle constraints.

📌 Problem Overview

Given:

Start location (USA)
End location (USA)
Fuel price dataset
Vehicle constraints:
        Maximum range: 500 miles
        Fuel efficiency: 10 miles per gallon

The API:
    Fetches the driving route
    Identifies optimal fuel stops based on cost efficiency
    Ensures the vehicle never exceeds its 500-mile range
    Calculates total fuel consumed
    Returns total fuel cost

🏗 Architecture Overview

The system is divided into four layers:

1️⃣ Routing Layer
    Uses OpenRouteService API
    Single API call retrieves:
        Route geometry
        Total distance

2️⃣ Fuel Data Layer
    Fuel CSV enriched with latitude & longitude (preprocessed)
    Loaded into memory on Django startup
    Indexed using KDTree for fast spatial lookup

3️⃣ Optimization Layer
    Greedy refueling strategy:
        Vehicle starts with full tank
        When remaining range < threshold, nearest cheapest station within radius is selected
        Tank refilled
    Ensures no more than 500 miles are traveled without refueling

4️⃣ Cost Calculation Layer
    Total gallons used = total_distance / 10
    Total cost calculated per fuel stop

⚡ Performance Optimizations
    Fuel dataset loaded once into memory
    KDTree enables O(log n) nearest-neighbor search
    Route API responses cached (to minimize external API calls)
    No repeated geocoding at runtime

🛠 Tech Stack
    Python 3.x
    Django (latest stable)
    Django REST Framework
    OpenRouteService (Routing API)
    NumPy / SciPy (KDTree)
    Pandas
    python-dotenv

fuel_optimizer/
│
├── route/
│   ├── services/
│   │   ├── routing_service.py
│   │   ├── fuel_loader.py
│   │   ├── optimization_service.py
│   │
│   ├── data/
│   │   └── fuel_prices_enriched.csv
│   │
│   ├── views.py
│   ├── urls.py
│
├── manage.py
├── .env
└── README.md


🔑 Setup Instructions
1️⃣ Clone Repository
    git clone <repository_url>
    cd fuel_optimizer
2️⃣ Create Virtual Environment
    python -m venv venv
    source venv/bin/activate  
3️⃣ Install Dependencies
    pip install -r requirements.txt
4️⃣ Get OpenRouteService API Key

    Sign up at: https://openrouteservice.org/
    Create a token
    Copy API key
5️⃣ Create .env File
    ORS_API_KEY=your_api_key_here
6️⃣ Run Server
    python manage.py runserver

📡 API Usage
Endpoint
POST /api/optimize/
Request Body
{
  "start": "New York, NY",
  "end": "Chicago, IL"
}

Sample Response
{
  "route": {
    "distance_miles": 790.42,
    "fuel_stops": [
      {
        "truckstop_name": "Example Truckstop",
        "city": "Columbus",
        "state": "OH",
        "price_per_gallon": 3.25,
        "gallons_filled": 42.5,
        "cost": 138.12
      }
    ],
    "total_gallons_used": 79.04,
    "total_cost": 256.34
  }
}

🧠 Optimization Strategy
    Vehicle starts with full tank (50 gallons).
    As the vehicle moves along the route:
        Remaining range is tracked.
        When fuel is low, nearby stations (within radius) are queried.
        Cheapest station selected.
        Tank refilled.
    Continue until destination is reached.
    This approach balances:
        Computational efficiency
        Cost minimization
        API speed requirements

📊 Assumptions
    Vehicle starts with full tank.
    Fuel efficiency is constant (10 MPG).
    Stations are assumed valid if within defined radius of route.
    Greedy cost minimization strategy used.


✅ Key Highlights
    Single routing API call per request
    Preprocessed spatial fuel dataset
    Efficient KDTree indexing
    Clean service-layer separation
    Production-style architecture