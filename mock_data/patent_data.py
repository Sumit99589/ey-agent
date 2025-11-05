"""
Mock data for USPTO patent landscape
"""

PATENT_DATA = {
    "metformin": {
        "molecule": "Metformin",
        "active_patents": [
            {"patent_no": "US10234567", "title": "Extended release metformin formulation", "expiry": "2028-03-15", "assignee": "Generic Corp", "status": "Active"},
            {"patent_no": "US9876543", "title": "Metformin combination with DPP4 inhibitor", "expiry": "2026-11-20", "assignee": "Pharma Inc", "status": "Active"}
        ],
        "expired_patents": 45,
        "fto_status": "Moderate risk - several formulation patents active",
        "white_space": "Pediatric formulations, novel combinations with SGLT2 inhibitors"
    },
    "pirfenidone": {
        "molecule": "Pirfenidone",
        "active_patents": [
            {"patent_no": "US11234567", "title": "Pirfenidone nanoparticle formulation", "expiry": "2032-08-10", "assignee": "RespiTech", "status": "Active"},
            {"patent_no": "US10567890", "title": "Pirfenidone for chronic kidney disease", "expiry": "2030-05-22", "assignee": "Nephro Pharma", "status": "Active"}
        ],
        "expired_patents": 12,
        "fto_status": "Low risk - base molecule patent expired 2020",
        "white_space": "Alternative indications (CKD, liver fibrosis), combination therapies, improved bioavailability formulations"
    },
    "empagliflozin": {
        "molecule": "Empagliflozin",
        "active_patents": [
            {"patent_no": "US10987654", "title": "Empagliflozin base molecule", "expiry": "2025-12-30", "assignee": "Boehringer Ingelheim", "status": "Active"},
            {"patent_no": "US11456789", "title": "Empagliflozin for heart failure", "expiry": "2033-04-15", "assignee": "Boehringer Ingelheim", "status": "Active"}
        ],
        "expired_patents": 3,
        "fto_status": "High risk until 2026 - base patent expires soon",
        "white_space": "Post-2026 generic opportunities, fixed-dose combinations, pediatric use"
    },
    "semaglutide": {
        "molecule": "Semaglutide",
        "active_patents": [
            {"patent_no": "US11789012", "title": "Semaglutide peptide structure", "expiry": "2031-09-18", "assignee": "Novo Nordisk", "status": "Active"},
            {"patent_no": "US11234098", "title": "Oral semaglutide formulation", "expiry": "2034-02-28", "assignee": "Novo Nordisk", "status": "Active"},
            {"patent_no": "US10876543", "title": "Semaglutide for obesity", "expiry": "2032-11-05", "assignee": "Novo Nordisk", "status": "Active"}
        ],
        "expired_patents": 0,
        "fto_status": "Very high risk - strong patent estate through 2034",
        "white_space": "Limited - consider alternative GLP-1 molecules or biosimilar development post-2031"
    },
    "atorvastatin": {
        "molecule": "Atorvastatin",
        "active_patents": [],
        "expired_patents": 87,
        "fto_status": "Clear - all major patents expired",
        "white_space": "Novel formulations, combination products, alternative dosing regimens"
    },
    "nintedanib": {
        "molecule": "Nintedanib",
        "active_patents": [
            {"patent_no": "US10654321", "title": "Nintedanib base molecule", "expiry": "2026-08-15", "assignee": "Boehringer Ingelheim", "status": "Active"},
            {"patent_no": "US11098765", "title": "Nintedanib for systemic sclerosis-ILD", "expiry": "2029-06-30", "assignee": "Boehringer Ingelheim", "status": "Active"}
        ],
        "expired_patents": 8,
        "fto_status": "Moderate risk - base patent expires 2026",
        "white_space": "Post-2026 generic entry, alternative indications (other fibrosing diseases), novel formulations"
    }
}
