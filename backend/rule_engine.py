# rule_engine.py
from translations import TRANSLATIONS
from data import WEATHER_DATA

def generate_plan(farm):
    village = farm.get("village", "Karkal")
    crop = farm.get("crop", "Arecanut")
    soil_type = farm.get("soil_type", "")
    weather = WEATHER_DATA.get(village, WEATHER_DATA["Karkal"])

    actions = []
    
    # Rule 1: Heavy Rain = No Spray
    if weather["weather"] == "heavy_rain":
        a = TRANSLATIONS["actions"]["postpone_spray"]
        actions.append({
            "action_en": a["en"],
            "action_kn": a["kn"],
            "reason_en": "Heavy rain expected tomorrow",
            "reason_kn": "ನಾಳೆ ಭಾರೀ ಮಳೆ ಬರುವ ಸಾಧ್ಯತೆ ಇದೆ",
            "source": weather["source"],
            "escalation": False
        })
    else:
        a = TRANSLATIONS["actions"]["do_weeding"]
        actions.append({
            "action_en": a["en"],
            "action_kn": a["kn"],
            "reason_en": "Good weather for weeding",
            "reason_kn": "ಕಳೆ ತೆಗೆಯಲು ಉತ್ತಮ ಹವಾಮಾನ",
            "source": weather["source"],
            "escalation": False
        })

    # Rule 2: High Humidity = Check Disease
    if weather["humidity"] == "high":
        a = TRANSLATIONS["actions"]["check_yellow_leaf"]
        actions.append({
            "action_en": a["en"],
            "action_kn": a["kn"],
            "reason_en": "High humidity, disease risk",
            "reason_kn": "ಹೆಚ್ಚು ತೇವಾಂಶ, ರೋಗ ಬರುವ ಅಪಾಯವಿದೆ",
            "source": weather["source"],
            "escalation": False
        })

    # Assumption if soil missing
    if soil_type == "" or soil_type is None:
        assumption_en = "Soil type not given, using general advice for Karkal"
        assumption_kn = "ಮಣ್ಣಿನ ವಿಧ ಕೊಟ್ಟಿಲ್ಲ, ಕಾರ್ಕಳಕ್ಕೆ ಸಾಮಾನ್ಯ ಸಲಹೆ ನೀಡಲಾಗಿದೆ"
    else:
        assumption_en = f"Advice for {soil_type} soil"
        assumption_kn = f"{soil_type} ಮಣ್ಣಿಗೆ ಸಲಹೆ"

    return {
        "farm": farm,
        "assumption_en": assumption_en,
        "assumption_kn": assumption_kn,
        "actions": actions
    }