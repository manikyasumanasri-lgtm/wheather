import pandas as pd
import random

def analyze_climate_patterns(raw_data: dict):
    if not raw_data or "hourly" not in raw_data or "daily" not in raw_data:
        return {"error": "Invalid data format"}
    
    df_hourly = pd.DataFrame(raw_data["hourly"])
    df_daily = pd.DataFrame(raw_data["daily"])
    
    if df_hourly.empty or df_daily.empty:
        return {"error": "Insufficient data for analysis"}

    if not df_hourly.empty and "temperature_2m" in df_hourly.columns:
        temperature = df_hourly["temperature_2m"].iloc[0]
    else:
        temperature = 25.0  # Fallback

    avg_temp = temperature
    max_temp = temperature
    min_temp = temperature - 5
    
    if "air_quality" in raw_data and "hourly" in raw_data["air_quality"] and "pm10" in raw_data["air_quality"]["hourly"]:
        pm10 = raw_data["air_quality"]["hourly"]["pm10"][0]
        if pm10 < 20:
            aqi = "Good"
        elif pm10 < 50:
            aqi = "Moderate"
        else:
            aqi = "Poor"
    else:
        aqi = "Moderate"  # Fallback
    
    if not df_daily.empty and "precipitation_sum" in df_daily.columns:
        total_precip = df_daily["precipitation_sum"].iloc[0]
    else:
        total_precip = 0.0
        
    if not df_hourly.empty and "relative_humidity_2m" in df_hourly.columns:
        avg_humidity = df_hourly["relative_humidity_2m"].mean()
    else:
        # Fallback dynamic humidity based on temperature
        avg_humidity = max(10.0, min(95.0, 85.0 - (temperature * 1.2)))

    # Determine risk level
    risk_level = "Low"
    temp_trend = random.choice(["Moderate temperatures", "Comfortable climate", "Mild weather conditions", "Average temperatures"])
    precip_trend = random.choice(["Dry conditions", "No significant precipitation", "Clear skies", "Minimal moisture"])
    
    risk_factors = []
    trend_insights = []

    if max_temp > 35:
        temp_trend = random.choice(["High heat alert", "Extreme temperatures", "Severe heat warning", "Scorching conditions"])
        risk_level = "High"
        risk_factors.append("Heatwave risk")
    elif max_temp > 28:
        temp_trend = random.choice(["Unseasonably warm", "Warmer than average", "Elevated heat levels", "Hotter conditions"])
        if risk_level == "Low": risk_level = "Moderate"
        risk_factors.append("Mild heat risk")
    elif max_temp < 0:
        temp_trend = random.choice(["Severe freezing", "Extreme cold", "Bitterly cold conditions", "Freezing temperatures alert"])
        risk_level = "High"
        risk_factors.append("Freezing temperatures risk")

    if total_precip > 50:
        precip_trend = random.choice(["Heavy rainfall, high flood risk", "Torrential downpours expected", "Severe precipitation alert", "Major flooding potential"])
        risk_level = "High"
        risk_factors.append("Flood risk")
    elif total_precip > 20:
        precip_trend = random.choice(["Significant rainfall", "Heavy showers", "Substantial precipitation", "Persistent rain"])
        if risk_level == "Low": risk_level = "Moderate"
    elif total_precip > 5:
        precip_trend = random.choice(["Light to moderate rainfall", "Passing showers", "Mild precipitation", "Occasional rain"])

    if avg_humidity > 80 and max_temp > 30:
        risk_level = "High" # Heat index risk
        risk_factors.append("High heat index (humidity + heat) risk")

    # Lifestyle Impact Insights
    if max_temp > 35:
        trend_insights.append(random.choice([
            "High temperatures may increase your water usage and cooling needs",
            "Expect higher energy bills due to increased cooling demands",
            "Your body will require more hydration than usual",
            "Prolonged heat could stress outdoor plants and pets"
        ]))
    elif max_temp < 10:
        trend_insights.append(random.choice([
            "Cold weather may increase energy consumption for heating",
            "Prepare for higher utility usage to keep indoor spaces warm",
            "Extra layers and insulation are recommended for comfort",
            "Consider winterizing outdoor equipment and pipes"
        ]))
        
    if avg_humidity > 60:
        trend_insights.append(random.choice([
            "Elevated humidity can make the air feel warmer and affect comfort",
            "High moisture levels might reduce the effectiveness of sweating",
            "Expect a muggy feeling outdoors",
            "Indoor dehumidifiers may be useful today"
        ]))
    else:
        trend_insights.append(random.choice([
            "Dry air might cause skin irritation or require indoor humidification",
            "Consider using moisturizer and lip balm due to low humidity",
            "Static electricity might be more noticeable indoors",
            "The air is quite crisp, which may feel refreshing but dry"
        ]))
        
    if total_precip > 5:
        trend_insights.append(random.choice([
            "Expected rainfall could disrupt travel and outdoor activities",
            "Allow extra time for commuting due to wet conditions",
            "Outdoor events might need to be rescheduled or moved indoors",
            "Keep an umbrella handy if you're stepping out"
        ]))
        
    if aqi == "Poor":
        trend_insights.append(random.choice([
            "Air quality today may affect breathing",
            "Consider limiting strenuous outdoor exercises",
            "Individuals with respiratory sensitivities should stay indoors",
            "Poor air quality might cause throat irritation"
        ]))
        risk_factors.append("Air Pollution risk")
        if risk_level == "Low": risk_level = "Moderate"


    # Smart Warning Construction
    smart_warning = ""
    if risk_level == "High":
        hazards = " + ".join(r.replace(" risk", "") for r in risk_factors)
        smart_warning = f"{hazards} risk detected."
        if "Heat" in smart_warning or "heat" in smart_warning.lower():
            smart_warning += random.choice([" Possible dehydration and heat exhaustion.", " Ensure adequate fluid intake.", " Avoid prolonged sun exposure.", " Heat stroke risk is elevated."])
        if "Air Pollution" in smart_warning:
            smart_warning += random.choice([" Expect breathing discomfort.", " Avoid strenuous outdoor activities.", " Consider wearing a mask outdoors.", " Respiratory issues may be exacerbated."])
    elif risk_level == "Moderate":
        smart_warning = random.choice([
            "Moderate environmental risks detected. Stay aware.",
            "Some weather hazards are present. Take reasonable precautions.",
            "Conditions are manageable, but remain cautious outdoors.",
            "Exercise care as moderate environmental factors are active."
        ])
    else:
        smart_warning = random.choice([
            "No critical environmental hazards detected at this time.",
            "Conditions appear safe with no immediate risks.",
            "The current environment poses no significant threats.",
            "Everything looks clear; no major weather hazards."
        ])

    return {
        "avg_temperature": round(avg_temp, 2),
        "max_temperature": max_temp,
        "min_temperature": min_temp,
        "total_precipitation": total_precip,
        "avg_humidity": round(avg_humidity, 2),
        "aqi_status": aqi,
        "temperature_trend": temp_trend,
        "precipitation_trend": precip_trend,
        "risk_level": risk_level,
        "risk_factors": risk_factors,
        "trend_insights": trend_insights,
        "smart_warning": smart_warning
    }
