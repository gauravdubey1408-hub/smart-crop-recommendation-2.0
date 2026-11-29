import pandas as pd
import streamlit as st

try:
    import altair as alt
    HAS_ALTAIR = True
except Exception:
    HAS_ALTAIR = False

CROP_VISUALS = {
    "rice": ("🌾", "#15803D", "#DCFCE7"),
    "wheat": ("🌾", "#B45309", "#FEF3C7"),
    "maize": ("🌽", "#D97706", "#FEF9C3"),
    "sugarcane": ("🎋", "#166534", "#DCFCE7"),
    "mustard": ("🌼", "#CA8A04", "#FEF9C3"),
    "cotton": ("☁️", "#0369A1", "#E0F2FE"),
    "groundnut": ("🥜", "#9A3412", "#FFEDD5"),
    "soybean": ("🫘", "#4D7C0F", "#ECFCCB"),
    "potato": ("🥔", "#78350F", "#FEF3C7"),
    "onion": ("🧅", "#86198F", "#FAE8FF"),
    "tomato": ("🍅", "#B91C1C", "#FEE2E2"),
    "jute": ("🌿", "#166534", "#DCFCE7"),
    "millet": ("🌾", "#92400E", "#FEF3C7"),
    "barley": ("🌾", "#A16207", "#FEF9C3"),
    "pulses": ("🌱", "#15803D", "#DCFCE7"),
    "tea": ("🍵", "#0F766E", "#CCFBF1"),
    "coffee": ("☕", "#451A03", "#FFEDD5"),
}


def apply_farmer_theme() -> None:
    """Apply clean, high-contrast green & earthy agriculture styling across inputs, cards, and charts."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Hind:wght@400;500;600;700&family=Noto+Sans+Devanagari:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

        html, body, [class*="css"], .stApp, [data-testid="stAppViewContainer"] {
            font-family: 'Plus Jakarta Sans', 'Noto Sans Devanagari', 'Hind', sans-serif !important;
            color: #0F1F16 !important;
        }

        [data-testid="stAppViewContainer"] {
            background: #F4F8F3 !important;
        }

        section[data-testid="stSidebar"] {
            background-color: #E6EFE3 !important;
            border-right: 1px solid #BDD2B7 !important;
        }

        section[data-testid="stSidebar"] label,
        section[data-testid="stSidebar"] .stMarkdown,
        section[data-testid="stSidebar"] .stMarkdown p,
        section[data-testid="stSidebar"] .stMarkdown span,
        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3 {
            color: #0F1F16 !important;
        }

        /* Fix number inputs (acres, temp, rain), text inputs & selectboxes so they never turn pitch dark */
        [data-testid="stNumberInput"] input,
        [data-testid="stTextInput"] input {
            background-color: #FFFFFF !important;
            color: #0F1F16 !important;
            -webkit-text-fill-color: #0F1F16 !important;
            border: 1px solid #A7C4A0 !important;
            border-radius: 8px !important;
            font-weight: 600 !important;
        }

        [data-testid="stNumberInput"] button,
        [data-testid="stNumberInput"] [data-testid="stNumberInputStepDown"],
        [data-testid="stNumberInput"] [data-testid="stNumberInputStepUp"] {
            background-color: #EDF4EA !important;
            color: #0F1F16 !important;
            border-color: #A7C4A0 !important;
        }

        [data-testid="stNumberInput"] button svg,
        [data-testid="stNumberInput"] svg {
            fill: #0F1F16 !important;
            color: #0F1F16 !important;
        }

        [data-baseweb="select"] > div {
            background-color: #FFFFFF !important;
            color: #0F1F16 !important;
            border-color: #A7C4A0 !important;
            border-radius: 8px !important;
        }

        [data-baseweb="select"] span,
        [data-baseweb="select"] div {
            color: #0F1F16 !important;
        }

        [data-baseweb="popover"] ul,
        [data-baseweb="popover"] li {
            background-color: #FFFFFF !important;
            color: #0F1F16 !important;
        }

        [data-baseweb="popover"] li:hover {
            background-color: #DCFCE7 !important;
            color: #0F1F16 !important;
        }

        h1, h2, h3, h4, .stMarkdown p, .stMarkdown li, label, .stCaption {
            color: #0F1F16 !important;
        }

        /* Metric cards */
        [data-testid="stMetric"] {
            background-color: #FFFFFF !important;
            border: 1px solid #C6DBC1 !important;
            border-radius: 12px !important;
            padding: 0.8rem 1rem !important;
            box-shadow: 0 2px 8px rgba(15, 31, 22, 0.05) !important;
        }

        [data-testid="stMetricLabel"],
        [data-testid="stMetricLabel"] * {
            color: #374151 !important;
            font-weight: 600 !important;
        }

        [data-testid="stMetricValue"],
        [data-testid="stMetricValue"] * {
            color: #0F1F16 !important;
            font-weight: 700 !important;
        }

        /* Alert & info boxes */
        [data-testid="stAlert"] {
            background-color: #FEF3C7 !important;
            border: 1px solid #D97706 !important;
            border-radius: 12px !important;
        }

        [data-testid="stAlert"],
        [data-testid="stAlert"] * {
            color: #1F2937 !important;
        }

        /* Hero banner */
        .hero-banner {
            background: linear-gradient(120deg, #14532D 0%, #166534 60%, #15803D 100%);
            color: #FFFFFF !important;
            padding: 1.3rem 1.5rem;
            border-radius: 16px;
            margin-bottom: 1rem;
            box-shadow: 0 8px 20px rgba(20, 83, 45, 0.16);
        }

        .hero-banner h1,
        .hero-banner p,
        .hero-banner strong,
        .hero-banner span {
            color: #FFFFFF !important;
        }

        .hero-banner h1 {
            margin: 0 0 0.35rem 0 !important;
            font-size: 1.7rem !important;
            font-weight: 700 !important;
        }

        .hero-banner p {
            margin: 0 !important;
            font-size: 0.98rem !important;
        }

        .crop-visual-badge {
            width: 64px;
            height: 64px;
            border-radius: 14px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.9rem;
            border: 1.5px solid rgba(15, 31, 22, 0.18);
            margin-bottom: 0.35rem;
        }

        /* Primary & secondary buttons */
        .stButton > button[kind="primary"] {
            background-color: #166534 !important;
            color: #FFFFFF !important;
            border: 1px solid #14532D !important;
            min-height: 2.9rem;
            border-radius: 10px !important;
            font-weight: 600 !important;
            font-size: 1rem !important;
        }

        .stButton > button[kind="primary"]:hover {
            background-color: #14532D !important;
            color: #FFFFFF !important;
        }

        .stButton > button[kind="secondary"] {
            background-color: #FFFFFF !important;
            color: #0F1F16 !important;
            border: 1px solid #9BB894 !important;
            min-height: 2.6rem;
            border-radius: 10px !important;
            font-weight: 600 !important;
        }

        .stButton > button[kind="secondary"]:hover {
            background-color: #ECFDF5 !important;
            color: #0F1F16 !important;
        }

        @media (max-width: 768px) {
            .hero-banner h1 {
                font-size: 1.3rem !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_crop_card(
    rank: int,
    item: dict,
    crop_display_name: str,
    lang: str,
) -> None:
    """Render a clean, high-contrast crop card using native container + columns."""
    emoji, accent, bg = CROP_VISUALS.get(item["crop"], ("🌱", "#166534", "#DCFCE7"))
    risk_text = item["risk_hi"] if lang == "hi" else item["risk_en"]

    suitability_label = "उपयुक्तता स्कोर" if lang == "hi" else "Suitability Score"
    income_label = "अनुमानित आमदनी" if lang == "hi" else "Estimated Income"
    cost_label = "अनुमानित लागत" if lang == "hi" else "Estimated Investment"
    profit_label = "अनुमानित शुद्ध लाभ" if lang == "hi" else "Estimated Net Profit"
    risk_label = "जोखिम स्तर" if lang == "hi" else "Risk Level"
    duration_label = "अवधि" if lang == "hi" else "Duration"

    with st.container(border=True):
        c1, c2, c3, c4 = st.columns([1.1, 2.5, 2.2, 2.2])

        with c1:
            st.markdown(
                f'<div class="crop-visual-badge" style="background:{bg}; border-color:{accent};">{emoji}</div>',
                unsafe_allow_html=True,
            )
            st.markdown(f"**#{rank}**")

        with c2:
            st.markdown(f"### {crop_display_name}")
            st.markdown(f"**{duration_label}:** {item['duration']}")
            st.markdown(f"**{risk_label}:** {risk_text}")

        with c3:
            st.metric(suitability_label, f"{item['practical_score'] * 100:.1f}%")
            st.markdown(f"{cost_label}: **₹{item['estimated_investment']:,.0f}**")

        with c4:
            st.metric(profit_label, f"₹{item['estimated_profit']:,.0f}")
            st.markdown(f"{income_label}: **₹{item['estimated_income']:,.0f}**")


def render_analytics_charts(
    trend_series: list[dict],
    evaluated_items: list[dict],
    crop_name_formatter,
    lang: str,
) -> None:
    """Render visual analytics for 5-6 year weather trends, profit comparison, and yield/resilience."""
    st.subheader(
        "📊 मौसम रुझान, लाभ तुलना और उत्पादन विश्लेषण"
        if lang == "hi"
        else "📊 Weather Trends, Profit Comparison & Production Analytics"
    )

    tab1, tab2, tab3 = st.tabs([
        "🌦️ 5–6 वर्ष मौसम रुझान" if lang == "hi" else "🌦️ 5–6 Yr Weather Trend",
        "💰 लाभ व लागत तुलना" if lang == "hi" else "💰 Profit vs Investment",
        "🌾 अनुमानित उत्पादन" if lang == "hi" else "🌾 Yield & Resilience",
    ])

    trend_df = pd.DataFrame(trend_series)

    with tab1:
        if HAS_ALTAIR and not trend_df.empty:
            temp_chart = (
                alt.Chart(trend_df)
                .mark_line(point=True, color="#B45309", strokeWidth=3)
                .encode(
                    x=alt.X("year:O", title="वर्ष" if lang == "hi" else "Year"),
                    y=alt.Y("avg_temp_c:Q", title="औसत तापमान (°C)" if lang == "hi" else "Avg Temp (°C)"),
                    tooltip=["year", "avg_temp_c", "annual_rainfall_mm", "weather_anomaly_index"],
                )
                .properties(height=250)
            )
            rain_chart = (
                alt.Chart(trend_df)
                .mark_bar(color="#166534", opacity=0.85)
                .encode(
                    x=alt.X("year:O", title="वर्ष" if lang == "hi" else "Year"),
                    y=alt.Y("annual_rainfall_mm:Q", title="वार्षिक वर्षा (mm)" if lang == "hi" else "Annual Rain (mm)"),
                    tooltip=["year", "annual_rainfall_mm", "weather_anomaly_index"],
                )
                .properties(height=250)
            )
            col_a, col_b = st.columns(2)
            with col_a:
                st.altair_chart(temp_chart, use_container_width=True)
            with col_b:
                st.altair_chart(rain_chart, use_container_width=True)
        else:
            st.line_chart(trend_df.set_index("year")[["avg_temp_c"]])
            st.bar_chart(trend_df.set_index("year")[["annual_rainfall_mm"]])

    with tab2:
        if evaluated_items:
            fin_df = pd.DataFrame([
                {
                    "Crop": crop_name_formatter(it["crop"]),
                    "Net Profit (₹)": it["estimated_profit"],
                    "Investment (₹)": it["estimated_investment"],
                    "Gross Income (₹)": it["estimated_income"],
                }
                for it in evaluated_items
            ])
            st.bar_chart(fin_df.set_index("Crop")[["Net Profit (₹)", "Investment (₹)"]])
            st.dataframe(fin_df, use_container_width=True, hide_index=True)
        else:
            st.info("No crop comparison data available." if lang != "hi" else "तुलना के लिए फसल डेटा उपलब्ध नहीं है।")

    with tab3:
        if evaluated_items:
            prod_df = pd.DataFrame([
                {
                    "Crop": crop_name_formatter(it["crop"]),
                    "Yield (t/ha)": it["yield_t_ha"],
                    "Resilience (%)": round(it["resilience"] * 100, 1),
                    "Suitability (%)": round(it["practical_score"] * 100, 1),
                }
                for it in evaluated_items
            ])
            st.bar_chart(prod_df.set_index("Crop")[["Yield (t/ha)", "Resilience (%)"]])
            st.dataframe(prod_df, use_container_width=True, hide_index=True)
        else:
            st.info("No yield data available." if lang != "hi" else "उत्पादन डेटा उपलब्ध नहीं है।")