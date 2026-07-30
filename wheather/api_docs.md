# API Documentation

This document outlines the REST API endpoints provided by the Hyperlocal Climate Impact Narrator.

Base URL: `http://localhost:8000` (when running locally)

## Endpoints

### 1. Root / Health Check
- **Endpoint**: `/`
- **Method**: `GET`
- **Description**: Returns a welcome message. Use this to verify the API is running.

**Response (200 OK)**:
```json
{
  "message": "Welcome to the Hyperlocal Climate Impact Narrator"
}
```

### 2. Get Narrative
- **Endpoint**: `/narrative`
- **Method**: `GET`
- **Description**: Generates a localized climate narrative based on coordinates.

**Query Parameters**:
- `lat` (float, required): Latitude of the target location.
- `lon` (float, required): Longitude of the target location.
- `location_name` (string, optional): A readable name for the location (e.g., "New York"). Defaults to "your area".

**Response (200 OK)**:
```json
{
  "location": "New York",
  "latitude": 40.7128,
  "longitude": -74.006,
  "analysis": {
    "avg_temperature": 22.5,
    "max_temperature": 28.1,
    "min_temperature": 18.2,
    "total_precipitation": 5.4,
    "temperature_trend": "Warm and comfortable",
    "precipitation_trend": "Dry conditions, low rainfall"
  },
  "narrative": "In New York, we are observing warm and comfortable. This means you might see an increase in electricity usage due to cooling needs. Please stay hydrated. Furthermore, expect dry conditions, low rainfall. It's a good time to conserve water where possible."
}
```

### 3. Get History
- **Endpoint**: `/history`
- **Method**: `GET`
- **Description**: Retrieves previously generated narratives and insights from the database.

**Query Parameters**:
- `limit` (integer, optional): Number of records to return. Defaults to 10.

**Response (200 OK)**:
```json
[
  {
    "id": 1,
    "location_name": "New York",
    "latitude": 40.7128,
    "longitude": -74.006,
    "temperature_trend": "Warm and comfortable",
    "precipitation_trend": "Dry conditions, low rainfall",
    "narrative": "In New York...",
    "created_at": "2026-04-27T12:00:00Z"
  }
]
```
