from datetime import datetime

CROP_NAMES_HI = {
    "rice": "धान (चावल)",
    "wheat": "गेहूं",
    "maize": "मक्का",
    "sugarcane": "गन्ना",
    "mustard": "सरसों",
    "cotton": "कपास",
    "groundnut": "मूंगफली",
    "soybean": "सोयाबीन",
    "potato": "आलू",
    "onion": "प्याज",
    "tomato": "टमाटर",
    "jute": "जूट",
    "millet": "बाजरा / मोटा अनाज",
    "barley": "जौ",
    "pulses": "दालें (दलहन)",
    "tea": "चाय",
    "coffee": "कॉफी",
}

STATE_NAMES_HI = {
    "uttar pradesh": "उत्तर प्रदेश",
    "tamil nadu": "तमिलनाडु",
    "maharashtra": "महाराष्ट्र",
    "madhya pradesh": "मध्य प्रदेश",
    "rajasthan": "राजस्थान",
    "punjab": "पंजाब",
    "haryana": "हरियाणा",
    "bihar": "बिहार",
    "west bengal": "पश्चिम बंगाल",
    "gujarat": "गुजरात",
    "karnataka": "कर्नाटक",
    "andhra pradesh": "आंध्र प्रदेश",
    "telangana": "तेलंगाना",
    "odisha": "ओडिशा",
    "jharkhand": "झारखंड",
    "chhattisgarh": "छत्तीसगढ़",
    "assam": "असम",
    "kerala": "केरल",
    "uttarakhand": "उत्तराखंड",
    "himachal pradesh": "हिमाचल प्रदेश",
}

DISTRICT_NAMES_HI = {
    "lucknow": "लखनऊ",
    "barabanki": "बाराबंकी",
    "kanpur nagar": "कानपुर नगर",
    "kanpur dehat": "कानपुर देहात",
    "varanasi": "वाराणसी",
    "prayagraj": "प्रयागराज",
    "gorakhpur": "गोरखपुर",
    "agra": "आगरा",
    "meerut": "मेरठ",
    "ayodhya": "अयोध्या",
    "chennai": "चेन्नई",
    "coimbatore": "कोयंबटूर",
    "madurai": "मदुरै",
    "salem": "सेलम",
    "tiruchirappalli": "तिरुपति / तिरुचिरापल्ली",
    "thanjavur": "तंजावुर",
    "vellore": "वेल्लोर",
    "erode": "इरोड",
}

MONTH_NAMES_HI = {
    1: "जनवरी",
    2: "फरवरी",
    3: "मार्च",
    4: "अप्रैल",
    5: "मई",
    6: "जून",
    7: "जुलाई",
    8: "अगस्त",
    9: "सितंबर",
    10: "अक्टूबर",
    11: "नवंबर",
    12: "दिसंबर",
}

SEASON_NAMES_HI = {
    "Kharif": "खरीफ",
    "Rabi": "रबी",
    "Zaid": "जायद",
}

UI_TEXT = {
    "en": {
        "app_title": "Smart Crop Recommendation System",
        "app_subtitle": "Practical crop planning based on location climate, recent weather shifts, soil health, and income potential.",
        "language_label": "Language / भाषा",
        "login_title": "Farmer Login (Mobile + OTP)",
        "login_desc": "Log in with your mobile number and OTP. Your details are saved in the local database.",
        "farmer_name": "Farmer Name",
        "mobile_number": "Mobile Number (10 digits)",
        "send_otp": "Send OTP",
        "otp_label": "Enter 6-Digit OTP",
        "verify_login": "Verify OTP & Continue",
        "logout": "Logout",
        "welcome_farmer": "Welcome",
        "sidebar_inputs": "Farm Planning Inputs",
        "use_current_month": "Use current month",
        "planning_month": "Planning month",
        "land_acres": "Land area (acres)",
        "crops_to_show": "Number of crops to display",
        "soil_section": "Soil Test Values",
        "rainfall_section": "Expected Monthly Rainfall (mm)",
        "location_section": "Farm Location",
        "state_label": "State / UT",
        "district_label": "District",
        "analyze_btn": "Analyze & Recommend Crops",
        "top_crops_heading": "Recommended Crops for Better Income",
        "suitability": "Suitability Score",
        "est_income": "Estimated Income",
        "est_investment": "Estimated Investment",
        "est_margin": "Estimated Net Profit",
        "risk_level": "Weather & Market Risk",
        "duration": "Crop Duration",
    },
    "hi": {
        "app_title": "स्मार्ट फसल सुझाव प्रणाली",
        "app_subtitle": "स्थान के मौसम, हाल के वर्षों के मौसम बदलाव, मिट्टी और संभावित कमाई के आधार पर व्यावहारिक फसल सुझाव।",
        "language_label": "भाषा / Language",
        "login_title": "किसान लॉगिन (मोबाइल + OTP)",
        "login_desc": "बिना पासवर्ड के मोबाइल नंबर और OTP से लॉगिन करें। आपकी जानकारी डेटाबेस में सुरक्षित रहेगी।",
        "farmer_name": "किसान का नाम",
        "mobile_number": "मोबाइल नंबर (10 अंक)",
        "send_otp": "OTP भेजें",
        "otp_label": "6 अंकों का OTP दर्ज करें",
        "verify_login": "OTP सत्यापित करें और आगे बढ़ें",
        "logout": "लॉगआउट",
        "welcome_farmer": "नमस्ते",
        "sidebar_inputs": "खेती योजना विवरण",
        "use_current_month": "वर्तमान महीना चुनें",
        "planning_month": "योजना का महीना",
        "land_acres": "भूमि (एकड़ में)",
        "crops_to_show": "दिखाने योग्य फसलों की संख्या",
        "soil_section": "मिट्टी जांच के मान",
        "rainfall_section": "अनुमानित मासिक वर्षा (mm)",
        "location_section": "खेत का स्थान",
        "state_label": "राज्य / केंद्र शासित प्रदेश",
        "district_label": "जिला",
        "analyze_btn": "विश्लेषण करें और फसल सुझाएं",
        "top_crops_heading": "बेहतर कमाई के लिए सुझाई गई फसलें",
        "suitability": "उपयुक्तता स्कोर",
        "est_income": "अनुमानित आमदनी",
        "est_investment": "अनुमानित लागत",
        "est_margin": "अनुमानित शुद्ध लाभ",
        "risk_level": "मौसम और बाजार जोखिम",
        "duration": "फसल अवधि",
    },
}


def t(lang: str, key: str) -> str:
    lang_code = "hi" if lang == "hi" else "en"
    return UI_TEXT.get(lang_code, UI_TEXT["en"]).get(key, key)


def format_crop_name(crop_key: str, lang: str) -> str:
    clean = str(crop_key or "").strip().lower()
    if lang == "hi":
        return CROP_NAMES_HI.get(clean, clean.title())
    return clean.title()


def format_state_name(state_name: str, lang: str) -> str:
    clean = str(state_name or "").strip()
    if lang == "hi":
        return STATE_NAMES_HI.get(clean.lower(), clean)
    return clean


def format_district_name(district_name: str, lang: str) -> str:
    clean = str(district_name or "").strip()
    if lang == "hi":
        return DISTRICT_NAMES_HI.get(clean.lower(), clean)
    return clean


def format_month_name(month: int, lang: str) -> str:
    if lang == "hi":
        return MONTH_NAMES_HI.get(int(month), str(month))
    return datetime(2024, int(month), 1).strftime("%B")


def format_season_name(season: str, lang: str) -> str:
    if lang == "hi":
        return SEASON_NAMES_HI.get(str(season), str(season))
    return str(season)