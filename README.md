# Logistics Route Management App

A web application designed to manage deliveries, visualize their locations on an interactive map, and calculate optimized delivery routes based on geographic distance.

This project was developed as a personal portfolio project to practice backend development, REST APIs, database management, and frontend integration.

## Features

- **Delivery Management:** Add new deliveries with customer name, address, weight, delivery time window, and phone number.
- **Geocoding:** Convert delivery addresses into geographic coordinates using Nominatim.
- **Route Calculation:** Calculate a delivery sequence using a nearest-neighbor approach based on geographic distance.
- **Interactive Map:** Visualize the depot, delivery locations, and route on a map.
- **Road Routing:** Display the route following actual streets using the OSRM routing service.
- **Delivery Status:** Mark deliveries as completed and automatically update the pending route.
- **Demo Data:** Includes sample deliveries to explore the application without entering real customer information.

## Screenshots

### Delivery Route Map
![Delivery Route Map](screenshots/mapa.png)

### Delivery Management
![Delivery Management](screenshots/entregas.png)

## Technologies Used

**Backend**
- Python
- Flask
- REST API
- SQLite
- Geopy

**Frontend**
- HTML
- CSS
- JavaScript
- Leaflet.js

**External Services**
- Nominatim (OpenStreetMap) for geocoding.
- OSRM for road route calculation.
- OpenStreetMap for map data.

## Project Structure

```text
app-logistica-demo/
│
├── backend/
│   └── app.py
│
├── frontend/
│   └── index.html
│
├── .gitignore
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/yenzigonzalo/app-logistica.git
cd app-logistica
```

### 2. Set up the virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install Flask Flask-Cors geopy
```

### 4. Run the backend

```bash
cd backend
python app.py
```

The API will be available at:

`http://localhost:5000`

### 5. Open the frontend

Open `frontend/index.html` in your browser.

Make sure the Flask backend is running to use the application.

## Notes

- The application uses sample data for demonstration purposes.
- The delivery time windows are stored as delivery information; they are not currently used as constraints in the route calculation.
- Geocoding and road routing rely on external services and require an internet connection.
- The project is intended as a local demonstration and learning project.

## Author

**Gonzalo Yenzi**

Programming student | Aspiring Backend Developer

GitHub: [@yenzigonzalo](https://github.com/yenzigonzalo)