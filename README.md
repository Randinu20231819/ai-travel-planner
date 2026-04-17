# 🌍 AI Travel Planner

A backend system that generates personalized travel itineraries using real-time location data and AI-powered descriptions. 
Integrates Google Maps Places API and Gemini AI to provide smart recommendations for attractions, hotels, and restaurants.
## 🚀 Features

- 📍 Generate travel itineraries based on city and duration
- 🏨 Suggest hotels with estimated pricing
- 🍔 Recommend top restaurants
- 💰 Calculate total trip cost
- 🤖 AI-generated descriptions for tourist places

## 🧠 Tech Stack

- Python (Flask)
- Google Maps Places API
- Gemini AI (Google Generative AI)
- REST API architecture

## 📦 API Endpoint

### POST /plan

### Request

```json
{
  "city": "Paris",
  "days": 3,
  "budget": 1000
}
```

### Response

```json
{
  "city": "Paris",
  "itinerary": {
    "Day 1": [...],
    "Day 2": [...],
    "Day 3": [...]
  },
  "estimated_cost": 250,
  "hotels": [...],
  "restaurants": [...]
}
```

## ▶️ How to Run

1. Clone the repository

```bash
git clone https://github.com/Randinu20231819/ai-travel-planner.git
cd ai-travel-planner
```

2. Create a virtual environment

```bash
python -m venv venv
```

3. Activate the environment

Windows:
```bash
venv\Scripts\activate
```

Mac/Linux:
```bash
source venv/bin/activate
```

4. Install dependencies

```bash
pip install flask requests google-generativeai
```

5. Create a `.env` file

```env
GOOGLE_API_KEY=your_google_maps_api_key
GEMINI_API_KEY=your_gemini_api_key
```

6. Run the server

```bash
python app.py
```

7. Test the API using Postman or curl

```
POST http://127.0.0.1:5000/plan
```
