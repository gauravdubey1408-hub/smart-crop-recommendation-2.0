from agronomy_climate import CROP_AGRONOMY, compute_resilience_score

ACRE_TO_HECTARE = 0.404686

# (indicative_yield_tonnes_per_ha, indicative_price_inr_per_tonne, indicative_cost_inr_per_ha)
CROP_ECONOMICS = {
    "rice": (3.8, 23500, 68000),
    "wheat": (3.4, 24500, 52000),
    "maize": (4.2, 22000, 48000),
    "sugarcane": (76.0, 3600, 148000),
    "mustard": (1.5, 61000, 39000),
    "cotton": (1.9, 68000, 66000),
    "groundnut": (2.1, 58000, 52000),
    "soybean": (1.6, 51000, 43000),
    "potato": (24.0, 15000, 152000),
    "onion": (24.0, 19000, 112000),
    "tomato": (28.0, 18500, 126000),
    "jute": (2.3, 52000, 61000),
    "millet": (1.9, 29000, 36000),
    "barley": (2.8, 22500, 41000),
    "pulses": (1.3, 68000, 36000),
    "tea": (1.9, 165000, 155000),
    "coffee": (1.1, 185000, 130000),
}


def evaluate_crops_for_farmer(
    eligible_crops: list[str],
    model_classes,
    probabilities,
    suitability_map: dict[str, float],
    state_name: str,
    month: int,
    land_acres: float,
    temperature_c: float,
    rainfall_mm: float,
    humidity_pct: float,
    top_n: int = 3,
    sort_mode: str = "income_resilient",
) -> list[dict]:
    """Rank eligible crops with income, investment, net profit, risk, and resilience."""
    prob_lookup = {
        str(cls).strip().lower(): float(prob)
        for cls, prob in zip(model_classes, probabilities)
    }
    eligible_set = {str(c).strip().lower() for c in eligible_crops}
    hectares = max(float(land_acres), 0.05) * ACRE_TO_HECTARE

    evaluated = []
    for crop_key in eligible_set:
        if crop_key not in CROP_ECONOMICS:
            continue

        yield_t_ha, price_per_tonne, cost_per_ha = CROP_ECONOMICS[crop_key]
        agro = CROP_AGRONOMY.get(crop_key, {})

        ml_prob = prob_lookup.get(crop_key, 0.0)
        profile_fit = float(suitability_map.get(crop_key, 0.5))

        resilience, risk_en, risk_hi = compute_resilience_score(
            crop_key=crop_key,
            state_name=state_name,
            month=month,
            temperature_c=temperature_c,
            rainfall_mm=rainfall_mm,
            humidity_pct=humidity_pct,
        )

        # Adjust effective yield slightly by resilience so weather risk reflects in realistic income
        resilience_yield_factor = 0.72 + (0.36 * resilience)
        effective_yield_t_ha = yield_t_ha * resilience_yield_factor

        estimated_income = effective_yield_t_ha * price_per_tonne * hectares
        estimated_investment = cost_per_ha * hectares
        estimated_profit = estimated_income - estimated_investment

        # Overall practical score blending ML fit, climate resilience, and return ratio
        return_ratio = max(0.0, min(1.5, (estimated_profit / max(estimated_investment, 1.0)) + 0.5))
        normalized_return = min(1.0, return_ratio / 1.5)

        practical_score = (
            0.40 * resilience
            + 0.35 * (0.65 * ml_prob + 0.35 * profile_fit)
            + 0.25 * normalized_return
        )

        evaluated.append({
            "crop": crop_key,
            "ml_probability": ml_prob,
            "profile_fit": profile_fit,
            "resilience": resilience,
            "practical_score": round(max(0.0, min(1.0, practical_score)), 4),
            "risk_en": risk_en,
            "risk_hi": risk_hi,
            "duration": agro.get("duration_days", "90–120 days"),
            "yield_t_ha": round(effective_yield_t_ha, 2),
            "estimated_income": round(estimated_income, 2),
            "estimated_investment": round(estimated_investment, 2),
            "estimated_profit": round(estimated_profit, 2),
        })

    if sort_mode == "highest_profit":
        evaluated.sort(key=lambda x: x["estimated_profit"], reverse=True)
    elif sort_mode == "lowest_risk":
        evaluated.sort(key=lambda x: (x["resilience"], x["estimated_profit"]), reverse=True)
    else:
        evaluated.sort(key=lambda x: x["practical_score"], reverse=True)

    limit = max(1, min(int(top_n), len(evaluated))) if evaluated else 0
    return evaluated[:limit]