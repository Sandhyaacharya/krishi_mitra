# data.py - Demo data for Karkal

WEATHER_DATA = {
    "Karkal": {"weather": "heavy_rain", "temp": 28, "humidity": "high", "source": "IMD Weather, Karkal"},
    "Mangaluru": {"weather": "sunny", "temp": 32, "humidity": "medium", "source": "IMD Weather, Mangaluru"},
}

MANDI_PRICES = [
    {"crop": "Arecanut", "mandi": "Karkal", "price": 45500, "trend": "rising", "source": "Agmarknet, 04-Dec-2026"},
    {"crop": "Paddy", "mandi": "Karkal", "price": 2300, "trend": "falling", "source": "Agmarknet, 04-Dec-2026"},
    {"crop": "Coconut", "mandi": "Mangaluru", "price": 35, "trend": "rising", "source": "Agmarknet, 04-Dec-2026"},
]

FARMS = []  # We will save farms here for demo, no DB needed
RECORDS = [] # Expense / Income here