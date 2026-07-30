from flask import Blueprint, request, jsonify

from ..database import db_session
from ..models import InsightRecord
from ..auth import token_required
from ..services.weather_service import fetch_weather_data, get_coordinates, fetch_air_quality
from ..services.analysis import analyze_climate_patterns
from ..services.narrative import generate_climate_narrative

climate_bp = Blueprint('climate', __name__)

@climate_bp.route("/weather", methods=["GET"])
@token_required
def get_weather(current_user):
    lat = request.args.get('lat', type=float)
    lon = request.args.get('lon', type=float)
    
    if lat is None or lon is None:
        return jsonify({"detail": "lat and lon are required"}), 400
        
    data = fetch_weather_data(lat, lon)
    if not data:
        return jsonify({"detail": "Failed to fetch weather data"}), 500
    return jsonify(data), 200

@climate_bp.route("/generate-narrative", methods=["POST"])
@token_required
def create_narrative(current_user):
    data = request.json
    if not data or 'location_name' not in data:
        return jsonify({"detail": "location_name is required"}), 400
        
    location_name = data.get('location_name')

    # 1. Geocode
    coords = get_coordinates(location_name)
    if not coords:
        return jsonify({"detail": "Could not find coordinates for location"}), 404

    lat = coords["lat"]
    lon = coords["lon"]
    official_name = coords["name"]

    # 2. Fetch
    raw_data = fetch_weather_data(lat, lon)
    if not raw_data:
        return jsonify({"detail": "Failed to fetch weather data"}), 500
        
    aqi_data = fetch_air_quality(lat, lon)
    if aqi_data:
        raw_data["air_quality"] = aqi_data

    # 3. Analyze
    analysis_results = analyze_climate_patterns(raw_data)
    if "error" in analysis_results:
        return jsonify({"detail": analysis_results["error"]}), 500

    # 4. Generate Narrative
    narrative = generate_climate_narrative(analysis_results, official_name)

    # 5. Store (Optional)
    with db_session() as db:
        record = InsightRecord(
            location_name=official_name,
            latitude=lat,
            longitude=lon,
            temperature_trend=analysis_results.get("temperature_trend", ""),
            precipitation_trend=analysis_results.get("precipitation_trend", ""),
            risk_level=analysis_results.get("risk_level", "Low"),
            narrative=narrative
        )
        db.add(record)
        db.commit()
    
    return jsonify({
        "analysis": analysis_results,
        "narrative": narrative
    }), 200

@climate_bp.route("/history", methods=["GET"])
@token_required
def get_history(current_user):
    limit = request.args.get('limit', default=10, type=int)
    
    with db_session() as db:
        records = db.query(InsightRecord).order_by(InsightRecord.created_at.desc()).limit(limit).all()
        # Convert objects to dicts
        records_list = [
            {
                "id": r.id,
                "location_name": r.location_name,
                "latitude": r.latitude,
                "longitude": r.longitude,
                "temperature_trend": r.temperature_trend,
                "precipitation_trend": r.precipitation_trend,
                "risk_level": r.risk_level,
                "narrative": r.narrative,
                "created_at": r.created_at.isoformat() if r.created_at else None
            } for r in records
        ]
        
    return jsonify(records_list), 200

