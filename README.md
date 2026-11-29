# Smart Crop Recommendation System — Updated V2

A Streamlit-based crop planning prototype using soil inputs, selected-month rainfall, current weather, and a Random Forest classifier.

## Project files

```text
smart_crop_ai_v2_updated/
├── app.py
├── model.py
├── weather.py
├── Crop.csv
├── india_districts.csv
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Run locally (Windows PowerShell)

1. Install Python 3.10 or newer.
2. Open PowerShell in this project folder.
3. Create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

5. Set your OpenWeather API key for the current PowerShell session:

```powershell
$env:OPENWEATHER_API_KEY="YOUR_OWN_API_KEY"
```

6. Start the app:

```powershell
streamlit run app.py
```

## Streamlit Community Cloud

In the app's Streamlit secrets settings, add:

```toml
OPENWEATHER_API_KEY = "YOUR_OWN_API_KEY"
```

The weather module reads the key from Streamlit secrets or the `OPENWEATHER_API_KEY` environment variable.

## Security

- `.env` and `.streamlit/secrets.toml` are ignored by Git.
- `.env.example` contains only a placeholder.
- Never commit a real API key.
- The previously uploaded key-like value should be revoked/rotated at OpenWeather if it was genuine.

## What this version fixes

- Uses the correct OpenWeather Current Weather endpoint: `https://api.openweathermap.org/data/2.5/weather`.
- Reads the API key at runtime from an environment variable or Streamlit secrets.
- Gives clearer errors for missing/invalid keys, unknown places, timeouts, and HTTP failures.
- Uses canonical filenames expected by the application.
- Validates required dataset columns, numeric inputs, missing values, month range, and class counts.
- Evaluates the model on a stratified holdout split, then refits the deployable model on all valid records.
- Keeps financial figures clearly labelled as indicative assumptions, not official or guaranteed values.

## Data limitations — read before real farm use

The supplied crop dataset has 1,500 rows, 17 crop classes, and 9 columns. Some crop classes have very few examples. It is a demonstration dataset and must not be described as official government or district-validated agricultural data.

The district CSV is a location list; it does not establish district-specific soil or climate conditions. OpenWeather city-name lookup may not resolve every district name. If a district cannot be found, use a nearby supported city only as a weather proxy and disclose that limitation.

The crop ranking, estimated yields, prices, costs, and margins are not validated farm prescriptions. Before production use, add validated local agronomy rules, multi-year district-level weather and soil data, irrigation availability, crop duration, sowing windows, current mandi prices, and field validation with agricultural experts/KVKs.

## Next production milestones

1. Integrate district-specific historical climate and soil data with provenance.
2. Add irrigation and water availability inputs.
3. Build crop calendars and locally validated sowing-window constraints.
4. Replace hard-coded illustrative economics with dated, sourced mandi/MSP and cost data.
5. Add field trials, model monitoring, uncertainty handling, and expert review.
