import os

import requests


WEATHER_URL = (
    "https://api.openweathermap.org/data/2.5/weather"
)


# ==========================================
# API KEY
# ==========================================

def _get_api_key():

    key = os.getenv(
        "OPENWEATHER_API_KEY",
        ""
    ).strip()

    if key:

        return key


    # Streamlit secrets support.

    try:

        import streamlit as st

        key = str(
            st.secrets.get(
                "OPENWEATHER_API_KEY",
                ""
            )
        ).strip()

        if key:

            return key

    except Exception:

        pass


    raise RuntimeError(
        "OPENWEATHER_API_KEY is not configured. "
        "Set your API key before using Automatic Weather."
    )


# ==========================================
# CURRENT WEATHER
# ==========================================

def get_weather(city, country_code="IN"):

    api_key = _get_api_key()

    params = {

        "q": f"{city},{country_code}",

        "appid": api_key,

        "units": "metric"

    }


    try:

        response = requests.get(

            WEATHER_URL,

            params=params,

            timeout=15

        )


        if response.status_code == 404:

            raise RuntimeError(
                f"Weather location '{city}' not found. "
                "Try a nearby major city."
            )


        if response.status_code == 401:

            raise RuntimeError(
                "Invalid OpenWeather API key. "
                "Check your API key."
            )


        response.raise_for_status()

        data = response.json()


    except requests.Timeout:

        raise RuntimeError(
            "Weather service timed out."
        )


    except requests.RequestException as exc:

        raise RuntimeError(
            f"Weather service error: {exc}"
        )


    if "main" not in data or not data.get("weather"):

        raise RuntimeError(
            "Invalid weather response."
        )


    rain_1h = float(
        data.get("rain", {}).get("1h", 0.0)
    )


    return {

        "temperature": float(
            data["main"]["temp"]
        ),

        "humidity": float(
            data["main"]["humidity"]
        ),

        "rain_1h": rain_1h,

        "description": (
            data["weather"][0]
            .get("description", "")
            .title()
        ),

        "place_name": data.get(
            "name",
            city
        )

    }


# ==========================================
# FIVE-DAY FORECAST
# ==========================================

FORECAST_URL = (
    "https://api.openweathermap.org/data/2.5/forecast"
)


def get_forecast(city, country_code="IN"):

    api_key = _get_api_key()

    params = {

        "q": f"{city},{country_code}",

        "appid": api_key,

        "units": "metric"

    }


    try:

        response = requests.get(

            FORECAST_URL,

            params=params,

            timeout=15

        )

        if response.status_code == 404:

            raise RuntimeError(
                f"Forecast location '{city}' not found."
            )

        if response.status_code == 401:

            raise RuntimeError(
                "Invalid OpenWeather API key."
            )

        response.raise_for_status()

        return response.json()


    except requests.Timeout:

        raise RuntimeError(
            "Forecast service timed out."
        )


    except requests.RequestException as exc:

        raise RuntimeError(
            f"Forecast request failed: {exc}"
        )