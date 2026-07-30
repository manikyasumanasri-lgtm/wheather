# Hyperlocal Climate Impact Narrator

The **Hyperlocal Climate Impact Narrator** is a Generative AI-powered backend system that translates raw environmental and weather data into simple, human-understandable narratives explaining climate impact at a hyperlocal level.

## System Architecture

The system is designed as a backend-driven data pipeline:
1. **Data Collection**: `modules/data_collection.py` fetches real-time and historical data from Open-Meteo.
2. **Preprocessing**: `modules/preprocessing.py` uses Pandas to clean, normalize, and structure raw data.
3. **Analysis**: `modules/analysis.py` identifies trends (temperature spikes, heavy rainfall).
4. **Narrative Generation**: `modules/narrative.py` translates the analytical results into a personalized, hyperlocal story using Google Gemini (or a fallback mock generator).
5. **API Layer**: `main.py` exposes REST APIs built with FastAPI to serve the insights.
6. **Automation**: `modules/scheduler.py` uses APScheduler to trigger periodic data fetches in the background.
7. **Storage**: `database.py` and `models.py` utilize SQLite and SQLAlchemy to store historical insights.

## Installation & Setup

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configuration**
   Create a `.env` file in the root directory (optional, but required for real LLM features).
   ```
   GEMINI_API_KEY=your_gemini_api_key_here
   DATABASE_URL=sqlite:///./climate_narrator.db
   ```
   *Note: If `GEMINI_API_KEY` is not provided, the system will fall back to a mock narrative generator.*

3. **Run the Application**
   ```bash
   uvicorn main:app --reload
   ```

## Workflow Explanation

1. The client requests a narrative by hitting `/narrative` with latitude and longitude.
2. The FastAPI endpoint calls `fetch_weather_data`.
3. The raw JSON from Open-Meteo is parsed into Pandas DataFrames via `clean_and_preprocess`.
4. `analyze_climate_patterns` calculates expected max/min temperatures, total precipitation, and assesses risk.
5. The processed context is passed to `generate_climate_narrative`.
6. Gemini (or the fallback) uses Prompt Engineering techniques to generate a story.
7. The insight and narrative are stored in the SQLite database and returned to the client.
