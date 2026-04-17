from flask import Flask, request, jsonify
import requests
import google.generativeai as genai

app = Flask(__name__)

# 🔐 API KEYS
GOOGLE_MAPS_API_KEY = "AIzaSyD0uQDOd5OJlBOQXZRLm-BW6_tx_SDCd8c"
GEMINI_API_KEY = "AIzaSyAJqkzERHdL8N1U4QFYhu2lGm6FDEanxjE"

# 🤖 Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")


# 🤖 AI Description Function (FIXED)
def generate_description(place_name):
    try:
        prompt = f"""
        Describe {place_name} as a tourist destination.
        Include:
        - why it is famous
        - historical or cultural importance
        - what visitors can experience

        Keep it short (2-3 sentences).
        """

        response = model.generate_content(prompt)

        print("GEMINI RAW:", response)

        # ✅ Extract text correctly
        if response.candidates:
            parts = response.candidates[0].content.parts
            if parts:
                return parts[0].text.strip()

        return "Interesting place to visit."

    except Exception as e:
        print("GEMINI ERROR:", e)
        return "Interesting place to visit."


@app.route("/")
def home():
    return "Backend is running 🚀"


@app.route("/plan", methods=["POST"])
def plan_trip():
    data = request.json

    city = data.get("city")
    days = int(data.get("days", 1))

    # 🌍 Get tourist attractions
    places_url = f"https://maps.googleapis.com/maps/api/place/textsearch/json?query=top+tourist+attractions+in+{city}&key={GOOGLE_MAPS_API_KEY}"
    places_response = requests.get(places_url)
    places_data = places_response.json()

    print("PLACES DATA:", places_data)

    places = []

    # ⚡ Limit AI calls (cost & speed)
    for place in places_data.get("results", [])[:5]:
        name = place["name"]

        # Only first 3 use AI
        if len(places) < 3:
            description = generate_description(name)
        else:
            description = "Popular place to visit."

        places.append({
            "name": name,
            "description": description
        })

    # 📅 Create itinerary
    itinerary = {}
    places_per_day = max(1, len(places) // days)

    for i in range(days):
        start = i * places_per_day
        end = start + places_per_day
        itinerary[f"Day {i+1}"] = places[start:end]

    # 🏨 Get hotels
    hotel_url = f"https://maps.googleapis.com/maps/api/place/textsearch/json?query=best+hotels+in+{city}&key={GOOGLE_MAPS_API_KEY}"
    hotel_response = requests.get(hotel_url)
    hotel_data = hotel_response.json()

    print("HOTEL DATA:", hotel_data)

    hotels = hotel_data.get("results", [])[:5]

    # 💰 Estimate hotel prices
    hotel_prices = []

    for hotel in hotels:
        rating = hotel.get("rating", 3)

        if rating >= 4.5:
            price = 120
        elif rating >= 4.0:
            price = 80
        else:
            price = 50

        hotel_prices.append(price)

    avg_hotel_price = sum(hotel_prices) / len(hotel_prices) if hotel_prices else 50

    # 💰 Total cost
    hotel_cost = avg_hotel_price * days
    food_cost = 20 * days
    activity_cost = 10 * len(places)

    total_cost = int(hotel_cost + food_cost + activity_cost)

    # 🍔 Get restaurants
    restaurant_url = f"https://maps.googleapis.com/maps/api/place/textsearch/json?query=best+restaurants+in+{city}&key={GOOGLE_MAPS_API_KEY}"
    restaurant_response = requests.get(restaurant_url)
    restaurant_data = restaurant_response.json()

    restaurants = restaurant_data.get("results", [])[:5]

    # 📦 Final response
    return jsonify({
        "city": city,
        "itinerary": itinerary,
        "estimated_cost": total_cost,
        "hotels": [
            {
                "name": hotel["name"],
                "rating": hotel.get("rating", "N/A")
            } for hotel in hotels
        ],
        "restaurants": [
            {
                "name": r["name"],
                "rating": r.get("rating", "N/A")
            } for r in restaurants
        ]
    })


if __name__ == "__main__":
    app.run(debug=True)