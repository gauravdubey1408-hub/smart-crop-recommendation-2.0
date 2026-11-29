from datetime import datetime

# State -> Broad Agro-Climatic Zone mapping
STATE_CLIMATE_ZONE = {
    "uttar pradesh": "indo_gangetic_plains",
    "bihar": "indo_gangetic_plains",
    "punjab": "indo_gangetic_plains",
    "haryana": "indo_gangetic_plains",
    "uttarakhand": "himalayan_foothills",
    "himachal pradesh": "himalayan_foothills",
    "tamil nadu": "tropical_peninsular_south",
    "kerala": "tropical_peninsular_south",
    "karnataka": "tropical_peninsular_south",
    "andhra pradesh": "tropical_peninsular_south",
    "telangana": "tropical_peninsular_south",
    "maharashtra": "central_deccan_semi_arid",
    "madhya pradesh": "central_deccan_semi_arid",
    "chhattisgarh": "central_deccan_semi_arid",
    "rajasthan": "arid_semi_arid_west",
    "gujarat": "arid_semi_arid_west",
    "west bengal": "eastern_humid_delta",
    "odisha": "eastern_humid_delta",
    "assam": "eastern_humid_delta",
    "jharkhand": "eastern_humid_delta",
}

# Zone-specific typical temperature & rainfall ranges (indicative planning baseline)
ZONE_PROFILES = {
    "indo_gangetic_plains": {
        "typical_temp_c": (16.0, 36.0),
        "winter_min_temp_c": 8.0,
        "summer_peak_temp_c": 42.0,
        "recent_5_6yr_shift": "Higher summer heat spikes, delayed monsoon onset, and sudden pre-harvest rain spells in recent years.",
        "alert_en": "Indo-Gangetic Zone: Watch for late monsoon start and sudden heat/unseasonal rain during harvest.",
        "alert_hi": "गंगा-मैदानी क्षेत्र: मानसून में देरी और कटाई के समय अचानक गर्मी या बेमौसम बारिश से सावधान रहें।",
    },
    "tropical_peninsular_south": {
        "typical_temp_c": (24.0, 37.0),
        "winter_min_temp_c": 20.0,
        "summer_peak_temp_c": 39.0,
        "recent_5_6yr_shift": "No severe winter chill; warmer nights, erratic northeast/southwest monsoon bursts, and dry spells.",
        "alert_en": "Peninsular / Tamil Nadu Zone: Mild winter temperatures; prioritize heat-tolerant and moisture-smart crops.",
        "alert_hi": "दक्षिणी / तमिलनाडु क्षेत्र: सर्दियों में भी हल्की गर्मी रहती है; गर्मी सहने वाली और कम/संतुलित पानी वाली फसलें चुनें।",
    },
    "central_deccan_semi_arid": {
        "typical_temp_c": (18.0, 38.0),
        "winter_min_temp_c": 11.0,
        "summer_peak_temp_c": 43.0,
        "recent_5_6yr_shift": "Longer mid-season dry gaps during monsoon and intense daytime temperatures.",
        "alert_en": "Central / Deccan Zone: Mid-monsoon dry spells and high heat require drought-resilient planning.",
        "alert_hi": "मध्य/दक्कन क्षेत्र: मानसून के बीच सूखे अंतराल और तेज धूप को देखते हुए सूखा-सहनशील योजना बनाएं।",
    },
    "arid_semi_arid_west": {
        "typical_temp_c": (16.0, 41.0),
        "winter_min_temp_c": 8.0,
        "summer_peak_temp_c": 46.0,
        "recent_5_6yr_shift": "Extreme heatwaves, high evaporation loss, and sharp short-duration rainfall events.",
        "alert_en": "Western Semi-Arid Zone: High heat and evaporation; water-efficient crops perform more reliably.",
        "alert_hi": "पश्चिमी क्षेत्र: तेज गर्मी और पानी के वाष्पीकरण को देखते हुए कम पानी वाली फसलें अधिक सुरक्षित हैं।",
    },
    "eastern_humid_delta": {
        "typical_temp_c": (18.0, 35.0),
        "winter_min_temp_c": 11.0,
        "summer_peak_temp_c": 38.0,
        "recent_5_6yr_shift": "High humidity, heavy downpours/flooding pockets, and higher fungal/pest pressure.",
        "alert_en": "Eastern Humid Zone: High humidity and heavy rain pockets increase fungal and pest risk.",
        "alert_hi": "पूर्वी आर्द्र क्षेत्र: अधिक नमी और तेज बारिश से फफूंद व कीटों का खतरा बढ़ सकता है।",
    },
    "himalayan_foothills": {
        "typical_temp_c": (6.0, 28.0),
        "winter_min_temp_c": 1.0,
        "summer_peak_temp_c": 32.0,
        "recent_5_6yr_shift": "Irregular snowfall/frost timing and intense localized cloudbursts/hill rain.",
        "alert_en": "Foothills / Hill Zone: Temperature drops and sudden heavy rain require well-drained plots.",
        "alert_hi": "पहाड़ी/तराई क्षेत्र: तापमान में उतार-चढ़ाव और तेज बारिश के लिए जल निकासी का ध्यान रखें।",
    },
}

# Preferred zones & sowing/active months for realistic screening
# (Broad planning guide — not an official district advisory)
CROP_AGRONOMY = {
    "rice": {
        "zones": {"indo_gangetic_plains", "tropical_peninsular_south", "eastern_humid_delta", "central_deccan_semi_arid"},
        "months": {6, 7, 8, 10, 11},
        "temp_range": (21.0, 35.0),
        "heat_sensitivity": 0.65,
        "drought_sensitivity": 0.85,
        "excess_rain_tolerance": 0.80,
        "duration_days": "110–145 days",
    },
    "wheat": {
        "zones": {"indo_gangetic_plains", "central_deccan_semi_arid", "arid_semi_arid_west", "himalayan_foothills"},
        "months": {10, 11, 12},
        "temp_range": (12.0, 25.0),
        "heat_sensitivity": 0.90,  # Terminal heat in recent years hurts wheat strongly
        "drought_sensitivity": 0.55,
        "excess_rain_tolerance": 0.35,
        "duration_days": "115–135 days",
    },
    "maize": {
        "zones": {"indo_gangetic_plains", "tropical_peninsular_south", "central_deccan_semi_arid", "eastern_humid_delta", "himalayan_foothills"},
        "months": {2, 3, 6, 7, 10, 11},
        "temp_range": (18.0, 34.0),
        "heat_sensitivity": 0.55,
        "drought_sensitivity": 0.60,
        "excess_rain_tolerance": 0.45,
        "duration_days": "90–110 days",
    },
    "sugarcane": {
        "zones": {"indo_gangetic_plains", "tropical_peninsular_south", "central_deccan_semi_arid", "eastern_humid_delta"},
        "months": {2, 3, 10, 11},
        "temp_range": (20.0, 36.0),
        "heat_sensitivity": 0.45,
        "drought_sensitivity": 0.70,
        "excess_rain_tolerance": 0.65,
        "duration_days": "300–365 days",
    },
    "mustard": {
        "zones": {"indo_gangetic_plains", "arid_semi_arid_west", "central_deccan_semi_arid"},
        "months": {10, 11},
        "temp_range": (10.0, 25.0),
        "heat_sensitivity": 0.75,
        "drought_sensitivity": 0.40,
        "excess_rain_tolerance": 0.30,
        "duration_days": "95–120 days",
    },
    "cotton": {
        "zones": {"central_deccan_semi_arid", "arid_semi_arid_west", "tropical_peninsular_south"},
        "months": {4, 5, 6, 7},
        "temp_range": (22.0, 37.0),
        "heat_sensitivity": 0.40,
        "drought_sensitivity": 0.45,
        "excess_rain_tolerance": 0.35,
        "duration_days": "150–180 days",
    },
    "groundnut": {
        "zones": {"tropical_peninsular_south", "arid_semi_arid_west", "central_deccan_semi_arid", "indo_gangetic_plains"},
        "months": {6, 7, 1, 2},
        "temp_range": (22.0, 35.0),
        "heat_sensitivity": 0.45,
        "drought_sensitivity": 0.45,
        "excess_rain_tolerance": 0.40,
        "duration_days": "100–125 days",
    },
    "soybean": {
        "zones": {"central_deccan_semi_arid", "tropical_peninsular_south", "indo_gangetic_plains"},
        "months": {6, 7},
        "temp_range": (20.0, 33.0),
        "heat_sensitivity": 0.60,
        "drought_sensitivity": 0.60,
        "excess_rain_tolerance": 0.45,
        "duration_days": "90–110 days",
    },
    "potato": {
        "zones": {"indo_gangetic_plains", "eastern_humid_delta", "himalayan_foothills", "central_deccan_semi_arid"},
        "months": {10, 11, 12},
        "temp_range": (12.0, 24.0),
        "heat_sensitivity": 0.88,
        "drought_sensitivity": 0.65,
        "excess_rain_tolerance": 0.30,
        "duration_days": "85–110 days",
    },
    "onion": {
        "zones": {"central_deccan_semi_arid", "indo_gangetic_plains", "tropical_peninsular_south", "arid_semi_arid_west"},
        "months": {10, 11, 12, 1},
        "temp_range": (15.0, 32.0),
        "heat_sensitivity": 0.55,
        "drought_sensitivity": 0.60,
        "excess_rain_tolerance": 0.30,
        "duration_days": "100–130 days",
    },
    "tomato": {
        "zones": {"indo_gangetic_plains", "tropical_peninsular_south", "central_deccan_semi_arid", "eastern_humid_delta", "himalayan_foothills"},
        "months": {1, 2, 6, 7, 10, 11},
        "temp_range": (18.0, 32.0),
        "heat_sensitivity": 0.65,
        "drought_sensitivity": 0.65,
        "excess_rain_tolerance": 0.35,
        "duration_days": "75–100 days",
    },
    "millet": {
        "zones": {"arid_semi_arid_west", "central_deccan_semi_arid", "tropical_peninsular_south", "indo_gangetic_plains"},
        "months": {6, 7, 8},
        "temp_range": (24.0, 38.0),
        "heat_sensitivity": 0.25,
        "drought_sensitivity": 0.25,
        "excess_rain_tolerance": 0.45,
        "duration_days": "75–95 days",
    },
    "barley": {
        "zones": {"indo_gangetic_plains", "arid_semi_arid_west", "himalayan_foothills"},
        "months": {10, 11, 12},
        "temp_range": (12.0, 24.0),
        "heat_sensitivity": 0.70,
        "drought_sensitivity": 0.35,
        "excess_rain_tolerance": 0.35,
        "duration_days": "105–125 days",
    },
    "pulses": {
        "zones": {"central_deccan_semi_arid", "indo_gangetic_plains", "tropical_peninsular_south", "arid_semi_arid_west", "eastern_humid_delta"},
        "months": {6, 7, 10, 11},
        "temp_range": (18.0, 34.0),
        "heat_sensitivity": 0.50,
        "drought_sensitivity": 0.40,
        "excess_rain_tolerance": 0.35,
        "duration_days": "75–110 days",
    },
    "jute": {
        "zones": {"eastern_humid_delta", "indo_gangetic_plains"},
        "months": {3, 4, 5, 6},
        "temp_range": (24.0, 36.0),
        "heat_sensitivity": 0.45,
        "drought_sensitivity": 0.75,
        "excess_rain_tolerance": 0.75,
        "duration_days": "110–130 days",
    },
    "tea": {
        "zones": {"eastern_humid_delta", "himalayan_foothills", "tropical_peninsular_south"},
        "months": {3, 4, 5, 6, 7, 8, 9, 10},
        "temp_range": (15.0, 29.0),
        "heat_sensitivity": 0.65,
        "drought_sensitivity": 0.70,
        "excess_rain_tolerance": 0.65,
        "duration_days": "Perennial (year-round plucking)",
    },
    "coffee": {
        "zones": {"tropical_peninsular_south"},
        "months": {5, 6, 7, 8, 9, 10},
        "temp_range": (16.0, 28.0),
        "heat_sensitivity": 0.75,
        "drought_sensitivity": 0.70,
        "excess_rain_tolerance": 0.60,
        "duration_days": "Perennial (seasonal harvest)",
    },
}


def get_zone_for_state(state_name: str) -> str:
    key = str(state_name or "").strip().lower()
    return STATE_CLIMATE_ZONE.get(key, "central_deccan_semi_arid")


def get_zone_info(state_name: str) -> dict:
    zone = get_zone_for_state(state_name)
    profile = ZONE_PROFILES.get(zone, ZONE_PROFILES["central_deccan_semi_arid"])
    return {"zone_key": zone, **profile}


def get_recent_weather_trend_series(state_name: str, district_name: str, current_year: int = 2026) -> list[dict]:
    """Generate 6-year indicative weather shift series (last 5-6 years) tailored to climate zone."""
    zone_info = get_zone_info(state_name)
    base_low, base_high = zone_info["typical_temp_c"]
    base_avg_temp = round((base_low + base_high) / 2.0, 1)

    zone = zone_info["zone_key"]
    rain_base = {
        "indo_gangetic_plains": 920,
        "tropical_peninsular_south": 1050,
        "central_deccan_semi_arid": 860,
        "arid_semi_arid_west": 480,
        "eastern_humid_delta": 1450,
        "himalayan_foothills": 1350,
    }.get(zone, 900)

    # Gradual warming + year-to-year variability reflecting recent 5-6 year climate shifts
    temp_offsets = [-0.4, -0.1, 0.2, 0.4, 0.6, 0.8]
    rain_factors = [1.04, 0.92, 1.08, 0.85, 0.96, 0.90]
    anomaly_factors = [0.18, 0.26, 0.34, 0.45, 0.52, 0.58]

    years = [current_year - 5 + i for i in range(6)]
    series = []
    for idx, yr in enumerate(years):
        series.append({
            "year": yr,
            "avg_temp_c": round(base_avg_temp + temp_offsets[idx], 1),
            "annual_rainfall_mm": int(round(rain_base * rain_factors[idx])),
            "weather_anomaly_index": round(anomaly_factors[idx], 2),
            "location_label": f"{district_name}, {state_name}",
        })
    return series


def compute_resilience_score(
    crop_key: str,
    state_name: str,
    month: int,
    temperature_c: float,
    rainfall_mm: float,
    humidity_pct: float,
) -> tuple[float, str, str]:
    """Return (resilience_0_to_1, risk_label_en, risk_label_hi) considering 5-6 yr weather shifts."""
    crop = str(crop_key or "").strip().lower()
    zone_info = get_zone_info(state_name)
    agro = CROP_AGRONOMY.get(crop, {
        "zones": set(ZONE_PROFILES.keys()),
        "months": set(range(1, 13)),
        "temp_range": (15.0, 35.0),
        "heat_sensitivity": 0.5,
        "drought_sensitivity": 0.5,
        "excess_rain_tolerance": 0.5,
    })

    score = 0.75

    # 1. Zone & sowing/active month alignment
    if zone_info["zone_key"] in agro["zones"]:
        score += 0.12
    else:
        score -= 0.28

    if int(month) in agro["months"]:
        score += 0.10
    else:
        score -= 0.22

    # 2. Temperature match + recent heatwave penalty
    t_min, t_max = agro["temp_range"]
    if temperature_c > t_max:
        over_heat = min((temperature_c - t_max) / 10.0, 0.40)
        score -= over_heat * (0.5 + 0.5 * agro["heat_sensitivity"])
    elif temperature_c < t_min:
        cold_gap = min((t_min - temperature_c) / 10.0, 0.35)
        score -= cold_gap * 0.6

    # Recent 5-6 year warming trend impact on heat-sensitive crops
    score -= 0.08 * agro["heat_sensitivity"]

    # 3. Rainfall & humidity stress
    if rainfall_mm < 35:
        score -= 0.18 * agro["drought_sensitivity"]
    elif rainfall_mm > 260 and agro["excess_rain_tolerance"] < 0.5:
        score -= 0.18 * (1.0 - agro["excess_rain_tolerance"])

    if humidity_pct > 85 and agro["excess_rain_tolerance"] < 0.55:
        score -= 0.08

    resilience = max(0.05, min(1.0, round(score, 3)))

    if resilience >= 0.72:
        return resilience, "Low Risk (Resilient)", "कम जोखिम (मजबूत)"
    if resilience >= 0.48:
        return resilience, "Moderate Risk", "मध्यम जोखिम"
    return resilience, "High Risk (Weather Sensitive)", "अधिक जोखिम (मौसम संवेदनशील)"


def get_eligible_crops_for_location_month(state_name: str, month: int, available_crops) -> list[str]:
    """Filter crops so different states/months show distinct, realistic options."""
    available = [str(c).strip().lower() for c in available_crops]
    zone_key = get_zone_for_state(state_name)
    m = int(month)

    strict_matches = []
    for crop in available:
        info = CROP_AGRONOMY.get(crop)
        if not info:
            continue
        if zone_key in info["zones"] and m in info["months"]:
            strict_matches.append(crop)

    if strict_matches:
        return strict_matches

    # Fallback: same climate zone regardless of month (clearly less ideal)
    zone_matches = [
        crop for crop in available
        if crop in CROP_AGRONOMY and zone_key in CROP_AGRONOMY[crop]["zones"]
    ]
    return zone_matches if zone_matches else available