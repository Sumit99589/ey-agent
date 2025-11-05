"""
Mock data for EXIM (Export-Import) trade intelligence
"""

EXIM_DATA = {
    "metformin": {
        "molecule": "Metformin",
        "api_exports": {
            "india": {"volume_mt": 15000, "value_usd_m": 180, "top_destinations": ["USA", "Germany", "Brazil"]},
            "china": {"volume_mt": 28000, "value_usd_m": 290, "top_destinations": ["USA", "India", "Japan"]},
        },
        "formulation_imports": {
            "usa": {"volume_mt": 8000, "value_usd_m": 450, "top_sources": ["India", "China", "Israel"]},
            "germany": {"volume_mt": 3500, "value_usd_m": 210, "top_sources": ["India", "China"]},
        },
        "trend": "Growing exports from India to US, China dominance declining"
    },
    "atorvastatin": {
        "molecule": "Atorvastatin",
        "api_exports": {
            "india": {"volume_mt": 12000, "value_usd_m": 850, "top_destinations": ["USA", "UK", "Canada"]},
            "china": {"volume_mt": 18000, "value_usd_m": 980, "top_destinations": ["USA", "Germany", "France"]},
        },
        "formulation_imports": {
            "usa": {"volume_mt": 10000, "value_usd_m": 1200, "top_sources": ["India", "Canada", "China"]},
            "uk": {"volume_mt": 2800, "value_usd_m": 320, "top_sources": ["India", "China"]},
        },
        "trend": "Stable market, high competition, pricing pressure"
    },
    "pirfenidone": {
        "molecule": "Pirfenidone",
        "api_exports": {
            "india": {"volume_mt": 450, "value_usd_m": 120, "top_destinations": ["USA", "Europe", "Japan"]},
            "china": {"volume_mt": 650, "value_usd_m": 145, "top_destinations": ["USA", "Germany"]},
        },
        "formulation_imports": {
            "usa": {"volume_mt": 380, "value_usd_m": 890, "top_sources": ["India", "China", "Switzerland"]},
            "europe": {"volume_mt": 280, "value_usd_m": 650, "top_sources": ["India", "Switzerland"]},
        },
        "trend": "Growing demand, limited suppliers, opportunity for new entrants"
    },
    "empagliflozin": {
        "molecule": "Empagliflozin",
        "api_exports": {
            "india": {"volume_mt": 850, "value_usd_m": 285, "top_destinations": ["USA", "Germany", "Brazil"]},
            "china": {"volume_mt": 1200, "value_usd_m": 340, "top_destinations": ["USA", "Japan", "UK"]},
        },
        "formulation_imports": {
            "usa": {"volume_mt": 650, "value_usd_m": 1250, "top_sources": ["India", "Germany", "China"]},
            "brazil": {"volume_mt": 220, "value_usd_m": 380, "top_sources": ["India", "China"]},
        },
        "trend": "Rapidly growing segment, increasing API production in India"
    },
    "semaglutide": {
        "molecule": "Semaglutide",
        "api_exports": {
            "india": {"volume_mt": 85, "value_usd_m": 450, "top_destinations": ["USA", "Europe"]},
            "china": {"volume_mt": 120, "value_usd_m": 580, "top_destinations": ["USA", "Germany", "Japan"]},
        },
        "formulation_imports": {
            "usa": {"volume_mt": 95, "value_usd_m": 2800, "top_sources": ["Denmark", "India", "China"]},
            "germany": {"volume_mt": 42, "value_usd_m": 1200, "top_sources": ["Denmark", "India"]},
        },
        "trend": "High-value molecule, limited manufacturing capability, IP constraints"
    }
}
