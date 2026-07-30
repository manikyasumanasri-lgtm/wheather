import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "tinyllama"

def generate_climate_narrative(analysis: dict, location: str) -> str:
    temp = analysis.get("avg_temperature", 25)
    humidity = analysis.get("avg_humidity", 50)
    precip = analysis.get("total_precipitation", 0)
    aqi = analysis.get("aqi_status", "Good")

    prompt = f"""
    You are an expert environmental scientist and a hyper-local climate impact narrator. 
    Write a rich, highly detailed, and engaging 4-sentence paragraph describing the current weather conditions for {location}.
    
    Current Data:
    - Average Temperature: {temp}°C
    - Relative Humidity: {humidity}%
    - Total Precipitation: {precip}mm
    - Air Quality Index (AQI): {aqi}
    
    Guidelines:
    - Do not use markdown formatting like asterisks.
    - Write smoothly, professionally, and naturally.
    - Explain how these combined conditions specifically feel to the human body.
    - Provide a practical piece of lifestyle or health advice based on these exact metrics.
    """
    
    try:
        payload = {
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        }
        response = requests.post(OLLAMA_URL, json=payload, timeout=120)
        response.raise_for_status()
        data = response.json()
        return data.get("response", "").strip()
    except Exception as e:
        print(f"Ollama API Error: {e}")
        return f"[OLLAMA NOT RUNNING] Please ensure Ollama is installed and running with the '{MODEL_NAME}' model. Fallback Data -> In {location}: Temp {temp}°C, Humidity {humidity}%, Precip {precip}mm, AQI {aqi}."
