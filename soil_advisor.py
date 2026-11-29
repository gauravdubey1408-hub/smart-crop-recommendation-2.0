def get_soil_tips(
    N: float,
    P: float,
    K: float,
    ph: float,
    lang: str = "hi",
) -> list[str]:
    """Generate practical, non-prescriptive soil care tips based on N, P, K, and pH."""
    tips: list[str] = []

    if ph < 5.8:
        tips.append(
            "मिट्टी अम्लीय (Acidic, pH कम) है: कृषि विशेषज्ञ की सलाह से चूना (Agricultural Lime) और जैविक खाद का संतुलित उपयोग करें।"
            if lang == "hi"
            else "Soil is slightly acidic (low pH): consult local agronomy guidance on lime amendment and organic compost."
        )
    elif ph > 7.8:
        tips.append(
            "मिट्टी क्षारीय (Alkaline, pH अधिक) है: हरी खाद, गोबर/कम्पोस्ट और जल निकासी सुधारने पर ध्यान दें।"
            if lang == "hi"
            else "Soil tends toward alkaline (high pH): green manure, compost, and good drainage help nutrient availability."
        )
    else:
        tips.append(
            "मिट्टी का pH संतुलित श्रेणी में है: फसल की जरूरत के अनुसार संतुलित पोषण बनाए रखें।"
            if lang == "hi"
            else "Soil pH is in a balanced range: maintain balanced nutrient management for the chosen crop."
        )

    if N < 40:
        tips.append(
            "नाइट्रोजन (N) कम दिख रहा है: पत्तियों व बढ़वार के लिए जैविक खाद या विभाजित खुराक (split application) पर विचार करें।"
            if lang == "hi"
            else "Nitrogen (N) is on the lower side: consider organic matter and split nutrient application per crop stage."
        )
    elif N > 110:
        tips.append(
            "नाइट्रोजन (N) अधिक है: अतिरिक्त खाद से बचें, वरना फसल में बढ़वार अधिक और कीट/गिरने का जोखिम बढ़ सकता है।"
            if lang == "hi"
            else "Nitrogen (N) is high: avoid excess nitrogen to reduce lodging and pest pressure."
        )

    if P < 30:
        tips.append(
            "फॉस्फोरस (P) कम है: जड़ विकास के लिए बुवाई के समय मिट्टी परीक्षण के अनुसार संतुलित फॉस्फोरस दें।"
            if lang == "hi"
            else "Phosphorus (P) is low: support early root establishment based on soil test guidance."
        )

    if K < 35:
        tips.append(
            "पोटाश (K) कम है: दाने/फल की गुणवत्ता और मौसम तनाव सहने की क्षमता के लिए पोटाश संतुलन महत्वपूर्ण है।"
            if lang == "hi"
            else "Potassium (K) is low: adequate potash supports grain/fruit quality and stress tolerance."
        )

    return tips