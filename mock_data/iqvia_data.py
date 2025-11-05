"""
Mock data for IQVIA market intelligence
"""

IQVIA_MARKET_DATA = {
    "respiratory": {
        "therapy_area": "Respiratory",
        "market_size_usd_m": 45000,
        "cagr_percent": 6.5,
        "top_diseases": [
            {"disease": "COPD", "market_size": 18000, "growth": 5.2, "competition": "High"},
            {"disease": "Asthma", "market_size": 15000, "growth": 4.8, "competition": "High"},
            {"disease": "Idiopathic Pulmonary Fibrosis", "market_size": 3500, "growth": 12.5, "competition": "Low"},
            {"disease": "Bronchiectasis", "market_size": 1200, "growth": 9.8, "competition": "Low"}
        ],
        "key_players": ["GSK", "AstraZeneca", "Boehringer Ingelheim", "Novartis"]
    },
    "cardiovascular": {
        "therapy_area": "Cardiovascular",
        "market_size_usd_m": 78000,
        "cagr_percent": 5.8,
        "top_diseases": [
            {"disease": "Hypertension", "market_size": 28000, "growth": 4.5, "competition": "Very High"},
            {"disease": "Heart Failure", "market_size": 22000, "growth": 7.2, "competition": "High"},
            {"disease": "Atrial Fibrillation", "market_size": 15000, "growth": 8.5, "competition": "Medium"},
            {"disease": "Pulmonary Hypertension", "market_size": 6500, "growth": 11.2, "competition": "Low"}
        ],
        "key_players": ["Novartis", "Pfizer", "Merck", "Bristol Myers Squibb"]
    },
    "diabetes": {
        "therapy_area": "Diabetes & Metabolic",
        "market_size_usd_m": 92000,
        "cagr_percent": 8.2,
        "top_diseases": [
            {"disease": "Type 2 Diabetes", "market_size": 65000, "growth": 7.5, "competition": "Very High"},
            {"disease": "Type 1 Diabetes", "market_size": 15000, "growth": 6.8, "competition": "High"},
            {"disease": "Diabetic Neuropathy", "market_size": 8000, "growth": 10.5, "competition": "Medium"},
            {"disease": "NASH", "market_size": 4000, "growth": 15.2, "competition": "Low"}
        ],
        "key_players": ["Novo Nordisk", "Eli Lilly", "Sanofi", "AstraZeneca"]
    },
    "oncology": {
        "therapy_area": "Oncology",
        "market_size_usd_m": 185000,
        "cagr_percent": 10.5,
        "top_diseases": [
            {"disease": "Lung Cancer", "market_size": 35000, "growth": 12.5, "competition": "Very High"},
            {"disease": "Breast Cancer", "market_size": 28000, "growth": 9.8, "competition": "Very High"},
            {"disease": "Multiple Myeloma", "market_size": 18000, "growth": 11.2, "competition": "High"},
            {"disease": "Rare Sarcomas", "market_size": 3200, "growth": 14.5, "competition": "Low"}
        ],
        "key_players": ["Roche", "Bristol Myers Squibb", "Merck", "AstraZeneca"]
    },
    "neurology": {
        "therapy_area": "Neurology",
        "market_size_usd_m": 38000,
        "cagr_percent": 7.8,
        "top_diseases": [
            {"disease": "Alzheimer's Disease", "market_size": 12000, "growth": 15.5, "competition": "Medium"},
            {"disease": "Parkinson's Disease", "market_size": 8500, "growth": 8.2, "competition": "Medium"},
            {"disease": "Multiple Sclerosis", "market_size": 11000, "growth": 6.5, "competition": "High"},
            {"disease": "ALS", "market_size": 1500, "growth": 18.5, "competition": "Low"}
        ],
        "key_players": ["Biogen", "Roche", "Novartis", "Teva"]
    }
}

INDIA_MARKET_DATA = {
    "respiratory": {
        "patient_burden_millions": 65,
        "market_size_usd_m": 1200,
        "local_competition": "Medium",
        "unmet_needs": "High access gap in rural areas, poor disease awareness"
    },
    "cardiovascular": {
        "patient_burden_millions": 125,
        "market_size_usd_m": 2500,
        "local_competition": "High",
        "unmet_needs": "Affordable treatment options, better diagnostics"
    },
    "diabetes": {
        "patient_burden_millions": 77,
        "market_size_usd_m": 1800,
        "local_competition": "Very High",
        "unmet_needs": "Patient education, lifestyle management support"
    },
    "neurology": {
        "patient_burden_millions": 8,
        "market_size_usd_m": 450,
        "local_competition": "Low",
        "unmet_needs": "Early diagnosis tools, specialized care availability"
    }
}
