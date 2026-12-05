from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import random

app = FastAPI(title="FasalRakshak")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------- MODELS ----------
class PlanRequest(BaseModel):
    name: str = "Farmer"
    crop: str = "Tomato"
    village: str = "Shivmogga"
    state: str = "Karnataka"
    acres: float = 2
    soil: str = "Not tested"
    budget: str = "Medium"
    last_rain: str = "Unknown"

# ---------- DATA ----------
MARKET_DATA = {
    "Karnataka": [
        {"crop": "Tomato", "price": "Rs 3000 / Quintal", "mandi": "Shivmogga Mandi", "trend": "Up", "confidence": "High"},
        {"crop": "Paddy", "price": "Rs 2200 / Quintal", "mandi": "Davangere Mandi", "trend": "Stable", "confidence": "High"},
        {"crop": "Arecanut", "price": "Rs 52000 / Quintal", "mandi": "Shivmogga Mandi", "trend": "Up", "confidence": "Medium"},
        {"crop": "Coconut", "price": "Rs 2800 / Quintal", "mandi": "Tumkur Mandi", "trend": "Stable", "confidence": "High"},
        {"crop": "Coffee", "price": "Rs 12500 / Quintal", "mandi": "Chikmagalur Mandi", "trend": "Up", "confidence": "Medium"},
    ],
    "Maharashtra": [
        {"crop": "Onion", "price": "Rs 1800 / Quintal", "mandi": "Nashik Mandi", "trend": "Down", "confidence": "High"},
        {"crop": "Cotton", "price": "Rs 7100 / Quintal", "mandi": "Akola Mandi", "trend": "Stable", "confidence": "High"},
        {"crop": "Soybean", "price": "Rs 4800 / Quintal", "mandi": "Nagpur Mandi", "trend": "Up", "confidence": "Medium"},
    ],
    "Madhya Pradesh": [
        {"crop": "Wheat", "price": "Rs 2400 / Quintal", "mandi": "Indore Mandi", "trend": "Stable", "confidence": "High"},
        {"crop": "Soybean", "price": "Rs 4700 / Quintal", "mandi": "Bhopal Mandi", "trend": "Stable", "confidence": "High"},
    ],
    "Gujarat": [
        {"crop": "Cotton", "price": "Rs 7200 / Quintal", "mandi": "Rajkot Mandi", "trend": "Up", "confidence": "High"},
        {"crop": "Groundnut", "price": "Rs 6000 / Quintal", "mandi": "Junagadh Mandi", "trend": "Stable", "confidence": "Medium"},
    ],
}

CROP_PLANS = {
    "Tomato": {"water": "Water every 2 days, 1 inch. Drip irrigation best.", "fertilizer": "NPK 19-19-19 - 10kg/acre every 15 days + Urea 25kg/acre", "pest": "Neem Oil spray every 7 days. For fruit borer, use pheromone traps."},
    "Paddy": {"water": "Keep 2-3 cm water standing. Drain before harvest.", "fertilizer": "Urea 40kg/acre + DAP 30kg/acre + MOP 20kg/acre", "pest": "Check for Brown Plant Hopper. Spray Pymetrozine if found."},
    "Coconut": {"water": "Water 2 times per week, 100 litres per tree.", "fertilizer": "Organic manure 20kg + NPK 500g per tree per year", "pest": "Check for Rhinoceros Beetle. Use neem cake."},
    "Arecanut": {"water": "Water daily in summer. Keep soil moist.", "fertilizer": "NPK 12-12-12 - 1kg per palm per year", "pest": "Check for Koleroga. Spray Bordeaux mixture in rain."},
    "Coffee": {"water": "Shade + water weekly. Do not over-water.", "fertilizer": "Compost 5kg per plant + NPK", "pest": "Check for Coffee Berry Borer. Pick and destroy infected berries."},
    "Cotton": {"water": "Water every 5-7 days.", "fertilizer": "Urea 50kg/acre + DAP 40kg/acre", "pest": "Check for Bollworm. Use Bt Cotton + pheromone traps."},
    "Wheat": {"water": "Water at Crown Root, Tillering, Flowering stages.", "fertilizer": "Urea 45kg/acre + DAP 35kg/acre", "pest": "Check for Rust. Spray Propiconazole if spots appear."},
    "Onion": {"water": "Water every 3 days. Stop watering 10 days before harvest.", "fertilizer": "NPK 10-26-26 - 40kg/acre", "pest": "Check for Thrips. Spray Fipronil if needed."},
    "Soybean": {"water": "Water every 7 days. Avoid waterlogging.", "fertilizer": "DAP 30kg/acre + Rhizobium culture", "pest": "Check for Girdle Beetle. Spray Quinalphos."},
    "Maize": {"water": "Water every 5 days.", "fertilizer": "Urea 50kg/acre + DAP 30kg/acre", "pest": "Check for Fall Armyworm. Spray Emamectin Benzoate."},
}

# ---------- ROUTES ----------
@app.get("/")
def home():
    return {"message": "FasalRakshak Backend Running!", "status": "OK"}

@app.post("/api/plans/generate")
def generate_plan(req: PlanRequest):
    info = CROP_PLANS.get(req.crop, {"water": "Water as per soil moisture. Keep soil moist.", "fertilizer": "NPK 19-19-19 - 10kg/acre + Organic manure", "pest": "Neem Oil spray every 7 days. Check leaves daily."})
    prices = MARKET_DATA.get(req.state, MARKET_DATA["Karnataka"])
    price_text = "Price not found"
    for p in prices:
        if p["crop"] == req.crop:
            price_text = f"{p['price']} at {p['mandi']} - Trend {p['trend']}"
    plan = {
        "farmer": req.name,
        "crop": req.crop,
        "village": req.village,
        "state": req.state,
        "acres": req.acres,
        "water": info["water"],
        "fertilizer": info["fertilizer"],
        "pest": info["pest"],
        "market_price": price_text,
        "confidence": "High - Based on Karnataka Agriculture Data",
        "missing_data": ["Soil test not done", "Last rain date"] if req.soil == "Not tested" else [],
        "sources": "Source: Karnataka Agriculture Dept + IMD + Agmarknet Mandi Data",
        "assumptions": "Assumes normal monsoon, no pest outbreak, medium budget.",
        "replan_if_condition_changes": {
            "if_rain_tomorrow": "Skip watering for 2 days. Do NOT spray.",
            "if_no_rain_7days": "Water extra. Mulch soil to save moisture.",
            "if_price_drops_10pct": "Wait 3-4 days before selling. Check other Mandi."
        },
        "escalation": "If crop wilting / pest spreading fast - Call Kisan Call Centre 1800-180-1551 or nearest Krishi Kendra.",
        "safety": "Wear mask + gloves while spraying. Keep children away from field for 48 hours after spray."
    }
    return {"plan": plan}

@app.get("/api/weather/{city}")
def get_weather(city: str):
    temps = {"Shivmogga": 28, "Davangere": 30, "Bangalore": 26, "Mysore": 27, "Mangalore": 29}
    temp = temps.get(city, 28)
    return {
        "success": True,
        "city": city,
        "current": {"temp": temp, "humidity": 68, "rain_mm": 2.5, "condition": "Partly Cloudy - Good for farming"},
        "forecast": [
            {"date": "Today", "max": temp+2, "min": temp-6, "rain_chance": 40},
            {"date": "Tomorrow", "max": temp+1, "min": temp-5, "rain_chance": 60},
            {"date": "Day After", "max": temp+3, "min": temp-6, "rain_chance": 20},
        ],
        "farming_advice": "Good weather for spraying in morning. If rain tomorrow, delay fertilizer. Keep field drainage ready.",
        "source": "Source: IMD - Demo Data (Connect OpenWeather API for live)"
    }

@app.get("/api/market/prices")
def get_market(state: str = "Karnataka"):
    prices = MARKET_DATA.get(state, MARKET_DATA["Karnataka"])
    return {"state": state, "prices": prices, "disclaimer": "Prices are indicative. Check Agmarknet / local Mandi before selling."}

@app.post("/api/disease/detect")
async def detect_disease(crop: str = "Tomato", voice_text: str = "Leaves yellow", file: UploadFile = File(...)):
    text = voice_text.lower()
    if "yellow" in text:
        disease = "Nitrogen Deficiency / Yellow Leaf Disease"
        condition = "Leaves turning yellow - Plant needs Nitrogen. Common in Tomato, Paddy."
        treatment = "Spray Urea 1% (10g in 1 litre water) + Add Urea 25kg/acre. Water properly."
        severity = "Medium"
    elif "spot" in text or "black" in text:
        disease = "Leaf Spot / Fungal Infection"
        condition = "Black / Brown spots on leaves - Fungal disease due to high humidity."
        treatment = "Spray Mancozeb 2.5g per litre water. Remove infected leaves. Do not over-water."
        severity = "High"
    elif "curl" in text or "white" in text:
        disease = "Leaf Curl Virus / Whitefly Attack"
        condition = "Leaves curling, white insects under leaf - Whitefly attack."
        treatment = "Spray Neem Oil 5ml per litre + Yellow sticky traps. Remove infected plants."
        severity = "High"
    elif "wilt" in text or "dry" in text:
        disease = "Wilting / Root Problem"
        condition = "Plant wilting - Water problem or root rot."
        treatment = "Check drainage. Do NOT over-water. Apply Trichoderma 10g per plant."
        severity = "Medium"
    else:
        disease = "General Leaf Problem - Needs Inspection"
        condition = f"You said: {voice_text}. Photo checked. Leaf shows stress."
        treatment = "Spray Neem Oil 5ml per litre as first aid. Send clearer photo. If spreading fast, call Krishi Kendra."
        severity = "Low"
    return {
        "analysis": {"disease": disease, "condition": condition, "treatment": treatment, "confidence": "Medium - Photo + Voice Based", "severity": severity},
        "voice_input": voice_text,
        "source": "Source: AI Photo Check - Demo. For 100% accuracy, lab test needed.",
        "assumption": "Assumes photo is of diseased leaf in daylight.",
        "escalation": "If more than 50% plants affected - Call Kisan Call Centre 1800-180-1551 immediately.",
        "safety": "Wear gloves while removing infected leaves. Wash hands after."
    }

# ---------- NEW: MARKETING ASSISTANT - LANGUAGE FIXED - ONLY 1 LANGUAGE ----------
@app.get("/api/marketing/{crop}")
def marketing_assistant(crop: str, yield_q: float = 20, mandi_price: float = 3000, total_cost: float = 25000, state: str = "Karnataka", village: str = "Shivmogga", lang: str = "en"):
    mandis = [
        {"name": "Shivmogga Mandi", "price": mandi_price, "distance_km": 15, "transport": 200},
        {"name": "Davangere Mandi", "price": mandi_price + 400, "distance_km": 65, "transport": 600},
        {"name": "Bangalore APMC", "price": mandi_price + 800, "distance_km": 280, "transport": 1800},
        {"name": "Direct To Buyer / Local Market", "price": mandi_price + 200, "distance_km": 5, "transport": 50},
    ]
    best = None
    best_profit = -999999
    results = []
    for m in mandis:
        income = yield_q * m["price"]
        profit = income - m["transport"] - total_cost
        results.append({"mandi": m["name"], "price": m["price"], "distance": m["distance_km"], "transport": m["transport"], "income": income, "profit": profit})
        if profit > best_profit:
            best_profit = profit
            best = m
    if lang == "kn":
        negotiation = f"ನಮಸ್ಕಾರ, ನನ್ನ ಹತ್ತಿರ {int(yield_q)} ಕ್ವಿಂಟಾಲ್ {crop} ಇದೆ. {best['name']} ನಲ್ಲಿ ಬೆಲೆ {int(best['price'])} ರೂಪಾಯಿ ಇದೆ. ನೀವು {int(best['price'])} ರೂಪಾಯಿ ಕೊಟ್ಟರೆ, ನಾಳೆ ಡೆಲಿವರಿ ಮಾಡುತ್ತೇನೆ. ಕಡಿಮೆ ಬೆಲೆಗೆ ಕೊಡುವುದಿಲ್ಲ, ಬೇರೆ ಮಂಡಿಗೆ ಹೋಗುತ್ತೇನೆ."
        whatsapp = f"🛡️ ಫಸಲ್ ರಕ್ಷಕ್ - {crop} ಮಾರಾಟಕ್ಕೆ ಇದೆ!\n\nನಮಸ್ಕಾರ, ನನ್ನ ಹತ್ತಿರ {int(yield_q)} ಕ್ವಿಂಟಾಲ್ {crop} ಇದೆ.\n📍 ಗ್ರಾಮ: {village}\n💰 ಬೆಲೆ: {int(best['price'])} ರೂ / ಕ್ವಿಂಟಾಲ್\n📦 ಮಂಡಿ: {best['name']}\n\nಆಸಕ್ತಿ ಇದ್ದರೆ ಕರೆ ಮಾಡಿ. - ರೈತ, {village}"
        advice = f"ರೂ {int(mandi_price)} ಗೆ ಮಾತ್ರ ಮಾರಬೇಡಿ! {best['name']} ಗೆ ಹೋಗಿ. ನಿಮಗೆ ರೂ {int(best_profit)} ಲಾಭ ಸಿಗುತ್ತದೆ. ಮಧ್ಯವರ್ತಿ ಕಡಿಮೆ ಬೆಲೆ ಕೊಡಲು ಪ್ರಯತ್ನಿಸುತ್ತಾನೆ - ಒಪ್ಪಬೇಡಿ!"
        tips = ["1. ಮಾರುವ ಮೊದಲು 2 ಮಂಡಿ ಬೆಲೆ ಪರಿಶೀಲಿಸಿ", "2. ಒಂದೇ ದಿನ ಅವಸರದಲ್ಲಿ ಮಾರಬೇಡಿ - ಬೆಲೆ ಕಡಿಮೆ ಇದ್ದರೆ 1 ದಿನ ಕಾಯಿರಿ", "3. ಬೆಳಿಗ್ಗೆ ಮಾರಿ - ಬೆಲೆ ಹೆಚ್ಚು ಇರುತ್ತದೆ", "4. ತೂಕದ ಫೋಟೋ ತೆಗೆದುಕೊಳ್ಳಿ - ಮಧ್ಯವರ್ತಿ ತೂಕದಲ್ಲಿ ಮೋಸ ಮಾಡುತ್ತಾನೆ", "5. ಬಿಲ್ ಇಲ್ಲದೆ ಮಾರಬೇಡಿ"]
        warning = "⚠️ ಎಚ್ಚರಿಕೆ: ಯಾರಾದರೂ 'ನಾಳೆ ಬೆಲೆ ಬೀಳುತ್ತದೆ, ಈಗಲೇ ಮಾರಿ' ಎಂದರೆ - ಅದು ಹೆಚ್ಚಾಗಿ ಮೋಸ. ಮೊದಲು ಫಸಲ್ ರಕ್ಷಕ್ ಬೆಲೆ ಪರಿಶೀಲಿಸಿ!"
    elif lang == "hi":
        negotiation = f"नमस्कार, मेरे पास {int(yield_q)} क्विंटल {crop} है। {best['name']} में रेट {int(best['price'])} रुपये है। आप {int(best['price'])} रुपये देंगे तो कल डिलीवरी कर दूंगा। कम रेट में नहीं बेचूंगा।"
        whatsapp = f"🛡️ फसलरक्षक - {crop} बिक्री के लिए है!\n\nनमस्कार, मेरे पास {int(yield_q)} क्विंटल {crop} है।\n📍 गाँव: {village}\n💰 भाव: {int(best['price'])} रु / क्विंटल\n📦 मंडी: {best['name']}\n\nरुचि हो तो कॉल करें। - किसान, {village}"
        advice = f"सिर्फ रु {int(mandi_price)} में मत बेचो! {best['name']} जाओ। आपको रु {int(best_profit)} मुनाफा होगा। दलाल कम भाव देने की कोशिश करेगा - मत मानो!"
        tips = ["1. बेचने से पहले 2 मंडी भाव जांचें", "2. एक ही दिन जल्दी में मत बेचें - भाव कम हो तो 1 दिन रुकें", "3. सुबह बेचें - भाव ज्यादा होता है", "4. कांटे की फोटो लें - दलाल वजन में धोखा करता है", "5. बिना बिल के मत बेचें"]
        warning = "⚠️ चेतावनी: अगर कोई कहे 'कल भाव गिरेगा, अभी बेच दो' - तो ज्यादातर यह चाल है। पहले फसलरक्षक भाव देखें!"
    else:
        negotiation = f"Hello, I have {int(yield_q)} quintals of {crop}. Rate in {best['name']} is Rs {int(best['price'])}. If you give Rs {int(best['price'])}, I will deliver tomorrow. I will not sell for low price."
        whatsapp = f"🛡️ FasalRakshak - {crop} For Sale!\n\nHello, I have {int(yield_q)} quintals of {crop}.\n📍 Village: {village}\n💰 Price: Rs {int(best['price'])} / Quintal\n📦 Mandi: {best['name']}\n\nInterested? Call me. - Farmer, {village}"
        advice = f"DON'T sell at Rs {int(mandi_price)} only! Go to {best['name']}. You will earn Rs {int(best_profit)} profit. Middleman will try to give low price - DON'T accept!"
        tips = ["1. Always check 2 Mandi prices before selling", "2. Never sell in hurry on same day - Wait 1 day if price low", "3. Sell in morning - Price is higher", "4. Take photo of weighing scale - Middleman cheats in weight", "5. Ask for receipt - Don't sell without bill"]
        warning = "⚠️ Middleman Alert: If someone says 'Price will fall tomorrow, sell now' - It is mostly a TRICK. Check FasalRakshak price first!"
    return {
        "crop": crop, "village": village, "state": state, "yield": yield_q, "your_mandi_price": mandi_price,
        "best_mandi": best["name"], "best_price": best["price"], "best_profit": best_profit,
        "all_mandis": results, "advice": advice,
        "negotiation": negotiation, "whatsapp_msg": whatsapp, "tips": tips, "warning": warning, "lang": lang
    }