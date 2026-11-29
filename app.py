from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
import numpy as np
import pandas as pd
import streamlit as st

from agronomy_climate import (
    get_eligible_crops_for_location_month,
    get_recent_weather_trend_series,
    get_zone_info,
)
from auth_db import (
    create_otp,
    get_farmer_by_phone,
    init_db,
    verify_otp_and_login,
)
from economics_planner import evaluate_crops_for_farmer
from i18n import (
    format_crop_name,
    format_district_name,
    format_month_name,
    format_season_name,
    format_state_name,
    t,
)
from model import train_model
from soil_advisor import get_soil_tips
from ui_components import (
    apply_farmer_theme,
    render_analytics_charts,
    render_crop_card,
)
from weather import get_weather

load_dotenv()
init_db()

BASE_DIR = Path(__file__).resolve().parent

st.set_page_config(
    page_title="Smart Crop Recommendation System",
    page_icon="🌾",
    layout="wide",
)


def get_season(month: int) -> str:
    if month in (6, 7, 8, 9, 10):
        return "Kharif"
    if month in (11, 12, 1, 2, 3):
        return "Rabi"
    return "Zaid"


def default_rainfall(month: int) -> int:
    return {
        1: 25, 2: 20, 3: 15, 4: 10,
        5: 25, 6: 100, 7: 250, 8: 220,
        9: 160, 10: 80, 11: 20, 12: 15,
    }.get(int(month), 50)


@st.cache_data
def load_location_data() -> pd.DataFrame:
    path = BASE_DIR / "india_districts.csv"
    if not path.exists():
        raise FileNotFoundError(f"Location dataset not found: {path}")

    df = pd.read_csv(path)
    df.columns = df.columns.astype(str).str.strip().str.lower()
    if not {"state", "district"}.issubset(df.columns):
        raise ValueError("india_districts.csv must contain state and district columns.")

    df = df.dropna(subset=["state", "district"]).copy()
    df["state"] = df["state"].astype(str).str.strip()
    df["district"] = df["district"].astype(str).str.strip()
    return df


@st.cache_resource
def load_ml_bundle():
    return train_model()


# Session defaults
if "lang" not in st.session_state:
    st.session_state.lang = "hi"
if not isinstance(st.session_state.get("farmer_profile"), dict):
    st.session_state.farmer_profile = None
if "otp_sent_phone" not in st.session_state:
    st.session_state.otp_sent_phone = ""
if "demo_otp_preview" not in st.session_state:
    st.session_state.demo_otp_preview = ""

apply_farmer_theme()

# Top language selector bar
top_l, top_r = st.columns([6, 2])
with top_r:
    lang_choice = st.selectbox(
        t(st.session_state.lang, "language_label"),
        options=["hi", "en"],
        index=0 if st.session_state.lang == "hi" else 1,
        format_func=lambda code: "हिंदी (Hindi)" if code == "hi" else "English",
        key="lang_selector",
    )
    st.session_state.lang = lang_choice

lang = st.session_state.lang

try:
    location_df = load_location_data()
    model, accuracy, balanced_accuracy, crop_df = load_ml_bundle()
except Exception as exc:
    st.error(f"Setup error: {exc}")
    st.stop()


# ==================================================
# STEP 1: MOBILE + OTP LOGIN GATE
# ==================================================

active_profile = st.session_state.get("farmer_profile")
if not isinstance(active_profile, dict) or not active_profile:
    st.session_state.farmer_profile = None

    st.markdown(
        f"""
        <div class="hero-banner">
            <h1>🌾 {t(lang, "app_title")}</h1>
            <p>{t(lang, "app_subtitle")}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.subheader(f"🔐 {t(lang, 'login_title')}")
    st.caption(t(lang, "login_desc"))

    c_loc1, c_loc2 = st.columns(2)
    states_list = sorted(location_df["state"].unique())
    default_state_idx = states_list.index("Uttar Pradesh") if "Uttar Pradesh" in states_list else 0

    with c_loc1:
        login_state = st.selectbox(
            t(lang, "state_label"),
            states_list,
            index=default_state_idx,
            format_func=lambda s: format_state_name(s, lang),
            key="login_state",
        )

    districts_list = sorted(
        location_df.loc[location_df["state"] == login_state, "district"].unique()
    )
    with c_loc2:
        login_district = st.selectbox(
            t(lang, "district_label"),
            districts_list,
            format_func=lambda d: format_district_name(d, lang),
            key="login_district",
        )

    c_info1, c_info2 = st.columns(2)
    with c_info1:
        farmer_name = st.text_input(
            t(lang, "farmer_name"),
            placeholder="रमेश कुमार / Ramesh Kumar" if lang == "hi" else "Enter farmer name",
            key="login_name",
        )
    with c_info2:
        phone_input = st.text_input(
            t(lang, "mobile_number"),
            placeholder="9876543210",
            key="login_phone",
        )

    existing_farmer = get_farmer_by_phone(phone_input)
    if isinstance(existing_farmer, dict) and not farmer_name.strip():
        st.info(
            f"{'पुराना रिकॉर्ड मिला' if lang == 'hi' else 'Existing profile found'}: **{existing_farmer.get('name', '')}**"
        )

    if st.button(f"📲 {t(lang, 'send_otp')}", type="secondary"):
        ok, msg, generated_otp = create_otp(phone_input)
        if ok:
            st.session_state.otp_sent_phone = phone_input
            st.session_state.demo_otp_preview = generated_otp
            st.success(msg)
        else:
            st.error(msg)

    if st.session_state.demo_otp_preview:
        st.info(
            f"{'डेमो OTP (टेस्टिंग के लिए)' if lang == 'hi' else 'Demo OTP (for testing)'}: "
            f"**{st.session_state.demo_otp_preview}**"
        )

    otp_entered = st.text_input(
        t(lang, "otp_label"),
        max_chars=6,
        key="login_otp_input",
    )

    if st.button(f"✅ {t(lang, 'verify_login')}", type="primary"):
        effective_name = farmer_name.strip() or (
            str(existing_farmer.get("name", "")) if isinstance(existing_farmer, dict) else ""
        )
        ok, msg, profile_res = verify_otp_and_login(
            phone=phone_input,
            otp_input=otp_entered,
            name=effective_name,
            state=login_state,
            district=login_district,
        )
        if ok and isinstance(profile_res, dict) and profile_res:
            st.session_state.farmer_profile = dict(profile_res)
            st.session_state.demo_otp_preview = ""
            st.rerun()
        else:
            st.error(msg)

    st.stop()


# ==================================================
# AUTHENTICATED FARMER DASHBOARD
# ==================================================

profile = st.session_state.get("farmer_profile")
if not isinstance(profile, dict) or not profile:
    st.session_state.farmer_profile = None
    st.stop()

farmer_display_name = str(profile.get("name") or "Farmer")
farmer_phone = str(profile.get("phone_number") or "")
farmer_district = format_district_name(str(profile.get("district") or ""), lang)
farmer_state = format_state_name(str(profile.get("state") or ""), lang)

with top_l:
    st.markdown(
        f"""
        <div class="hero-banner">
            <h1>🌾 {t(lang, "app_title")}</h1>
            <p>{t(lang, "welcome_farmer")}, <strong>{farmer_display_name}</strong> • 📱 {farmer_phone} • 📍 {farmer_district}, {farmer_state}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

if st.button(f"🚪 {t(lang, 'logout')}", key="logout_btn"):
    st.session_state.farmer_profile = None
    st.session_state.demo_otp_preview = ""
    st.rerun()


# ==================================================
# SIDEBAR INPUTS
# ==================================================

with st.sidebar:
    st.header(f"⚙️ {t(lang, 'sidebar_inputs')}")

    use_current = st.checkbox(t(lang, "use_current_month"), value=True)
    if use_current:
        month = datetime.now().month
    else:
        month = st.selectbox(
            t(lang, "planning_month"),
            range(1, 13),
            format_func=lambda m: format_month_name(m, lang),
        )

    land_acres = st.number_input(
        t(lang, "land_acres"),
        min_value=0.10,
        max_value=1000.0,
        value=1.0,
        step=0.25,
    )

    top_n = st.slider(
        t(lang, "crops_to_show"),
        min_value=1,
        max_value=8,
        value=3,
        step=1,
    )

    sort_mode = st.selectbox(
        "प्राथमिकता क्रम" if lang == "hi" else "Ranking Priority",
        options=["income_resilient", "highest_profit", "lowest_risk"],
        format_func=lambda mode: {
            "income_resilient": "बेहतर लाभ + मौसम सुरक्षा" if lang == "hi" else "Balanced Income & Resilience",
            "highest_profit": "सबसे अधिक अनुमानित लाभ" if lang == "hi" else "Highest Estimated Profit",
            "lowest_risk": "सबसे कम जोखिम" if lang == "hi" else "Lowest Risk",
        }[mode],
    )

    st.divider()
    st.subheader(f"🧪 {t(lang, 'soil_section')}")
    N = st.slider("Nitrogen (N)", 0, 140, 65)
    P = st.slider("Phosphorus (P)", 0, 140, 65)
    K = st.slider("Potassium (K)", 0, 140, 65)
    ph = st.slider("Soil pH", 4.0, 9.0, 6.5, 0.1)

    st.divider()
    st.subheader("🌦️ " + ("मौसम स्रोत" if lang == "hi" else "Weather Source"))
    weather_mode = st.radio(
        "Weather input",
        ["Automatic (Live API)", "Manual input"],
        format_func=lambda w: (
            ("लाइव मौसम (API)" if lang == "hi" else "Automatic (Live API)")
            if w == "Automatic (Live API)"
            else ("मैन्युअल दर्ज करें" if lang == "hi" else "Manual input")
        ),
        label_visibility="collapsed",
    )

    if weather_mode == "Manual input":
        manual_temperature = st.number_input(
            "Temperature (°C)", min_value=-10.0, max_value=60.0, value=28.0, step=0.5
        )
        manual_humidity = st.number_input(
            "Humidity (%)", min_value=0.0, max_value=100.0, value=65.0, step=1.0
        )
        manual_rain_1h = st.number_input(
            "Last hour rain (mm)", min_value=0.0, max_value=500.0, value=0.0, step=0.5
        )
        manual_weather_description = st.text_input(
            "Weather condition", value="Manual entry"
        )
    else:
        manual_temperature = 28.0
        manual_humidity = 65.0
        manual_rain_1h = 0.0
        manual_weather_description = "Not available"

    st.divider()
    rainfall = st.slider(
        t(lang, "rainfall_section"),
        0,
        500,
        default_rainfall(month),
    )


# ==================================================
# LOCATION SELECTION
# ==================================================

st.subheader(f"📍 {t(lang, 'location_section')}")
loc_c1, loc_c2 = st.columns(2)

states_all = sorted(location_df["state"].unique())
profile_state = str(profile.get("state") or "")
default_st_idx = states_all.index(profile_state) if profile_state in states_all else 0

with loc_c1:
    state = st.selectbox(
        t(lang, "state_label"),
        states_all,
        index=default_st_idx,
        format_func=lambda s: format_state_name(s, lang),
    )

districts_all = sorted(
    location_df.loc[location_df["state"] == state, "district"].unique()
)
profile_district = str(profile.get("district") or "")
default_dist_idx = districts_all.index(profile_district) if profile_district in districts_all else 0

with loc_c2:
    district = st.selectbox(
        t(lang, "district_label"),
        districts_all,
        index=default_dist_idx,
        format_func=lambda d: format_district_name(d, lang),
    )

season = get_season(month)
zone_info = get_zone_info(state)

m1, m2, m3, m4 = st.columns(4)
m1.metric("महीना" if lang == "hi" else "Month", format_month_name(month, lang))
m2.metric("ऋतु" if lang == "hi" else "Season", format_season_name(season, lang))
m3.metric("भूमि" if lang == "hi" else "Land", f"{land_acres:.2f} {'एकड़' if lang == 'hi' else 'acres'}")
m4.metric("अनुमानित वर्षा" if lang == "hi" else "Expected Rain", f"{rainfall} mm")

st.warning(zone_info["alert_hi"] if lang == "hi" else zone_info["alert_en"])


# ==================================================
# ANALYSIS & RECOMMENDATIONS
# ==================================================

if st.button(f"🌱 {t(lang, 'analyze_btn')}", type="primary", use_container_width=True):
    try:
        with st.spinner("मौसम और फसल उपयुक्तता का विश्लेषण हो रहा है..." if lang == "hi" else "Analyzing weather and crop suitability..."):
            if weather_mode == "Automatic (Live API)":
                try:
                    weather = get_weather(district)
                    weather_source = "LIVE API"
                except Exception as api_err:
                    st.warning(
                        f"{'लाइव मौसम नहीं मिल सका, क्षेत्रीय अनुमान का उपयोग हो रहा है' if lang == 'hi' else 'Live weather unavailable; using regional baseline'}: {api_err}"
                    )
                    t_lo, t_hi = zone_info["typical_temp_c"]
                    weather = {
                        "temperature": round((t_lo + t_hi) / 2.0, 1),
                        "humidity": 65.0,
                        "rain_1h": 0.0,
                        "description": "Regional baseline",
                        "place_name": district,
                    }
                    weather_source = "REGIONAL BASELINE"
            else:
                weather = {
                    "temperature": float(manual_temperature),
                    "humidity": float(manual_humidity),
                    "rain_1h": float(manual_rain_1h),
                    "description": manual_weather_description.strip() or "Manual entry",
                    "place_name": district,
                }
                weather_source = "MANUAL"

            sample = pd.DataFrame(
                [[
                    weather["temperature"],
                    rainfall,
                    weather["humidity"],
                    N,
                    P,
                    K,
                    ph,
                    month,
                ]],
                columns=["temperature", "rainfall", "humidity", "N", "P", "K", "ph", "month"],
            )

            probabilities = model.predict_proba(sample)[0]
            classes = model.classes_

            profiles = crop_df.groupby("crop").agg(
                temperature=("temperature", "median"),
                rainfall=("rainfall", "median"),
                humidity=("humidity", "median"),
                N=("N", "median"),
                P=("P", "median"),
                K=("K", "median"),
                ph=("ph", "median"),
                month_fit=("month", lambda vals: (vals == month).mean()),
            )

            scales = {
                "temperature": 15.0,
                "rainfall": 150.0,
                "humidity": 40.0,
                "N": 60.0,
                "P": 60.0,
                "K": 60.0,
                "ph": 1.5,
            }

            row_vals = sample.iloc[0]
            suitability_map = {}
            for crop_name in profiles.index:
                prof = profiles.loc[crop_name]
                dists = [
                    abs(float(row_vals[feat]) - float(prof[feat])) / sc
                    for feat, sc in scales.items()
                ]
                env_fit = max(0.0, 1.0 - float(np.mean(dists)))
                suitability_map[str(crop_name).strip().lower()] = round(
                    0.75 * env_fit + 0.25 * float(prof["month_fit"]),
                    4,
                )

            eligible = get_eligible_crops_for_location_month(state, month, profiles.index)

            recommendations = evaluate_crops_for_farmer(
                eligible_crops=eligible,
                model_classes=classes,
                probabilities=probabilities,
                suitability_map=suitability_map,
                state_name=state,
                month=month,
                land_acres=land_acres,
                temperature_c=weather["temperature"],
                rainfall_mm=rainfall,
                humidity_pct=weather["humidity"],
                top_n=top_n,
                sort_mode=sort_mode,
            )

        st.subheader(f"🏆 {t(lang, 'top_crops_heading')} ({len(recommendations)})")

        if not recommendations:
            st.error(
                "चयनित राज्य और महीने के लिए कोई उपयुक्त फसल नहीं मिली।"
                if lang == "hi"
                else "No suitable crops found for the selected state and month."
            )
        else:
            for idx, item in enumerate(recommendations, start=1):
                render_crop_card(
                    rank=idx,
                    item=item,
                    crop_display_name=format_crop_name(item["crop"], lang),
                    lang=lang,
                )

        # Weather summary
        st.subheader("🌦️ " + ("मौसम विवरण" if lang == "hi" else "Weather Summary"))
        w1, w2, w3, w4 = st.columns(4)
        w1.metric("स्थान / Place", format_district_name(weather["place_name"], lang))
        w2.metric("तापमान / Temp", f"{weather['temperature']:.1f} °C")
        w3.metric("नमी / Humidity", f"{weather['humidity']:.0f}%")
        w4.metric("स्रोत / Source", weather_source)

        # Visual analytics charts (5-6 yr weather shift, profit vs investment, yield/resilience)
        trend_series = get_recent_weather_trend_series(state, district, current_year=2026)
        render_analytics_charts(
            trend_series=trend_series,
            evaluated_items=recommendations,
            crop_name_formatter=lambda c: format_crop_name(c, lang),
            lang=lang,
        )

        # Soil & Nutrient Tips
        soil_tips = get_soil_tips(N=N, P=P, K=K, ph=ph, lang=lang)
        if soil_tips:
            st.subheader("🧪 " + ("मिट्टी व पोषण सुझाव" if lang == "hi" else "Soil & Nutrient Tips"))
            for tip_item in soil_tips:
                st.info(tip_item)

        st.caption(
            "नोट: आय, लागत और मौसम रुझान योजना-सहायता के लिए हैं; स्थानीय कृषि विभाग / KVK और मंडी भाव की पुष्टि अवश्य करें।"
            if lang == "hi"
            else "Note: Income, cost, and 5–6 year weather trend figures are decision-support estimates; verify locally with KVK and mandi rates."
        )

    except Exception as exc:
        st.error(f"Error: {exc}")