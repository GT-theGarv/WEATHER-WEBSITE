# Weather App

#live-demo:
https://weather-website-fiji.onrender.com/

A simple full-stack weather application. Enter a city name, pick which weather details you care about, and get live data pulled from the OpenWeatherMap API.

## Project Structure

```
PROJECT-WEATHER/
├── HTML/
│   ├── home.html       # Main page (form + checkboxes)
│   ├── home.js         # Handles form submission and fetches weather data
│   ├── homecss.css     # Styling
│   └── icon.jpg        # App icon
├── PYTHON/
│   ├── main.py         # FastAPI backend, calls OpenWeatherMap API
│   ├── dtos.py         # Pydantic request model
│   ├── .env            # Your API key (not committed to git)
│   ├── .env.example    # Template for required environment variables
│   ├── .gitignore
│   └── requirements.txt
└── README.md
```

## Features

- Enter any city name and get current weather data.
- Choose exactly which fields you want to see, grouped into:
  - **Temperature**: description, temperature, feels like, min/max temperature
  - **Atmosphere**: pressure, humidity, sea level, ground level, visibility, wind
  - **Sun**: sunrise, sunset
- Backend only returns the fields you selected — no extra clutter.

## Tech Stack

- **Frontend**: HTML, CSS, vanilla JavaScript
- **Backend**: FastAPI (Python)
- **Data source**: [OpenWeatherMap Current Weather API](https://openweathermap.org/current)

## Setup

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd PROJECT-WEATHER/PYTHON
```

### 2. Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate     # Windows
source venv/bin/activate  # macOS/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up your API key
1. Get a free API key from [OpenWeatherMap](https://openweathermap.org/api).
2. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
3. Open `.env` and paste in your key:
   ```
   api_key=your_actual_key_here
   ```

### 5. Run the server
```bash
uvicorn main:app --reload
```

The app will be available at:
```
http://127.0.0.1:8000
```

## How It Works

1. The user enters a city name and selects the fields they want on the frontend.
2. `home.js` sends a POST request to the FastAPI backend with the city and selected fields.
3. `main.py` calls the OpenWeatherMap API, extracts only the requested fields, and returns them as JSON.
4. The frontend renders the results dynamically on the page.

## API

### `GET /`
Serves the main `home.html` page.

### `POST /`
Fetches weather data for a given city.

**Request body:**
```json
{
  "city": "London",
  "fields": ["temp", "humidity", "description"]
}
```

**Response:**
```json
{
  "description": "clear sky",
  "temp": 18.5,
  "humidity": 60
}
```

## Notes

- Never commit your `.env` file — it's excluded via `.gitignore`. Use `.env.example` as a reference for what variables are needed.
- If you see an `invalid city name` or similar error in the response, double-check the spelling of the city you entered.

## License

This project is for personal/educational use.
