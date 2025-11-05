"""
Mock data for clinical trials from ClinicalTrials.gov
"""

CLINICAL_TRIALS_DATA = {
    "pirfenidone": {
        "molecule": "Pirfenidone",
        "total_trials": 156,
        "active_trials": [
            {
                "nct_id": "NCT05123456",
                "title": "Pirfenidone in Chronic Kidney Disease",
                "phase": "Phase 3",
                "status": "Recruiting",
                "sponsor": "University Hospital Boston",
                "indication": "Chronic Kidney Disease",
                "enrollment": 450,
                "start_date": "2023-06-15",
                "completion_date": "2026-12-30"
            },
            {
                "nct_id": "NCT05234567",
                "title": "Efficacy of Pirfenidone in NASH Fibrosis",
                "phase": "Phase 2",
                "status": "Active, not recruiting",
                "sponsor": "Hepatology Research Institute",
                "indication": "NASH",
                "enrollment": 180,
                "start_date": "2022-09-01",
                "completion_date": "2025-03-30"
            },
            {
                "nct_id": "NCT05345678",
                "title": "Pirfenidone for Post-COVID Lung Fibrosis",
                "phase": "Phase 2",
                "status": "Recruiting",
                "sponsor": "RespiCare Research",
                "indication": "Post-COVID Pulmonary Fibrosis",
                "enrollment": 120,
                "start_date": "2023-11-20",
                "completion_date": "2025-08-15"
            }
        ],
        "completed_trials": 98,
        "sponsor_analysis": {
            "academic": 45,
            "industry": 35,
            "mixed": 20
        },
        "indication_distribution": {
            "IPF": 65,
            "CKD": 15,
            "NASH": 12,
            "Others": 22
        }
    },
    "metformin": {
        "molecule": "Metformin",
        "total_trials": 2847,
        "active_trials": [
            {
                "nct_id": "NCT05456789",
                "title": "Metformin in Polycystic Ovary Syndrome",
                "phase": "Phase 4",
                "status": "Recruiting",
                "sponsor": "Women's Health Institute",
                "indication": "PCOS",
                "enrollment": 300,
                "start_date": "2023-08-10",
                "completion_date": "2025-12-20"
            },
            {
                "nct_id": "NCT05567890",
                "title": "Metformin for Cancer Prevention in Diabetics",
                "phase": "Phase 3",
                "status": "Recruiting",
                "sponsor": "National Cancer Institute",
                "indication": "Cancer Prevention",
                "enrollment": 5000,
                "start_date": "2022-03-15",
                "completion_date": "2028-06-30"
            },
            {
                "nct_id": "NCT05678901",
                "title": "Metformin in Pediatric Obesity",
                "phase": "Phase 3",
                "status": "Active, not recruiting",
                "sponsor": "Pediatric Endocrine Society",
                "indication": "Pediatric Obesity",
                "enrollment": 450,
                "start_date": "2021-10-05",
                "completion_date": "2025-04-15"
            }
        ],
        "completed_trials": 1823,
        "sponsor_analysis": {
            "academic": 1250,
            "industry": 380,
            "mixed": 193
        },
        "indication_distribution": {
            "Type 2 Diabetes": 1850,
            "PCOS": 285,
            "Cancer Prevention": 156,
            "Aging/Longevity": 98,
            "Others": 458
        }
    },
    "empagliflozin": {
        "molecule": "Empagliflozin",
        "total_trials": 287,
        "active_trials": [
            {
                "nct_id": "NCT05789012",
                "title": "Empagliflozin in Acute Heart Failure",
                "phase": "Phase 3",
                "status": "Recruiting",
                "sponsor": "CardioVascular Research Network",
                "indication": "Acute Heart Failure",
                "enrollment": 850,
                "start_date": "2023-05-22",
                "completion_date": "2026-09-30"
            },
            {
                "nct_id": "NCT05890123",
                "title": "SGLT2i in CKD Without Diabetes",
                "phase": "Phase 4",
                "status": "Recruiting",
                "sponsor": "Nephrology Associates",
                "indication": "CKD (non-diabetic)",
                "enrollment": 600,
                "start_date": "2023-07-10",
                "completion_date": "2026-11-15"
            }
        ],
        "completed_trials": 145,
        "sponsor_analysis": {
            "academic": 85,
            "industry": 125,
            "mixed": 35
        },
        "indication_distribution": {
            "Type 2 Diabetes": 145,
            "Heart Failure": 78,
            "CKD": 52,
            "Others": 12
        }
    },
    "nintedanib": {
        "molecule": "Nintedanib",
        "total_trials": 198,
        "active_trials": [
            {
                "nct_id": "NCT05901234",
                "title": "Nintedanib in Progressive Pulmonary Fibrosis",
                "phase": "Phase 3",
                "status": "Recruiting",
                "sponsor": "Boehringer Ingelheim",
                "indication": "Progressive Pulmonary Fibrosis",
                "enrollment": 650,
                "start_date": "2023-02-18",
                "completion_date": "2026-06-30"
            },
            {
                "nct_id": "NCT05012345",
                "title": "Nintedanib Plus Pirfenidone in IPF",
                "phase": "Phase 2",
                "status": "Active, not recruiting",
                "sponsor": "University of California",
                "indication": "IPF",
                "enrollment": 95,
                "start_date": "2022-11-08",
                "completion_date": "2025-05-20"
            }
        ],
        "completed_trials": 112,
        "sponsor_analysis": {
            "academic": 45,
            "industry": 98,
            "mixed": 23
        },
        "indication_distribution": {
            "IPF": 85,
            "SSc-ILD": 42,
            "Progressive Fibrosis": 38,
            "Others": 33
        }
    }
}
