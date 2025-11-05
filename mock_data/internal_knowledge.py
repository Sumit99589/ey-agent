"""
Mock internal knowledge base data
"""

INTERNAL_DOCS = {
    "strategy_2024": {
        "doc_id": "STRAT-2024-001",
        "title": "2024 Product Innovation Strategy",
        "date": "2024-01-15",
        "category": "Strategy",
        "summary": "Focus on respiratory and metabolic disease areas. Priority on repurposing existing molecules for orphan indications. Target: 3-5 innovative product concepts by Q4 2024.",
        "key_points": [
            "Respiratory diseases show high unmet need, particularly IPF and bronchiectasis",
            "Metabolic syndrome and diabetes complications represent growth opportunity",
            "Leverage existing manufacturing capabilities for rapid scale-up",
            "Target US market first, followed by EU and emerging markets"
        ]
    },
    "field_insights_q3_2024": {
        "doc_id": "FIELD-2024-Q3",
        "title": "Q3 2024 Field Intelligence Report",
        "date": "2024-09-30",
        "category": "Market Intelligence",
        "summary": "Physicians reporting increased demand for affordable IPF treatments. Growing interest in SGLT2 inhibitors for non-diabetic CKD patients. Competition intensifying in standard generics.",
        "key_points": [
            "IPF patient access limited by high cost of branded drugs ($10K+ per month)",
            "Nephrologists eager to prescribe SGLT2i for CKD without diabetes",
            "Oncology supportive care market underserved - opportunity for anti-fibrotics",
            "Pediatric formulations in high demand across multiple therapy areas"
        ]
    },
    "manufacturing_capabilities": {
        "doc_id": "MFG-CAP-2024",
        "title": "Manufacturing Capability Assessment",
        "date": "2024-06-20",
        "category": "Operations",
        "summary": "Current facilities capable of producing solid oral dosage forms, modified-release formulations, and sterile injectables. Limited peptide synthesis capability.",
        "key_points": [
            "Site 1 (India): High-volume oral solid dosage, API synthesis",
            "Site 2 (US): Modified-release, combination products, small-scale sterile",
            "Site 3 (EU): Oral liquids, pediatric formulations",
            "Gap: Peptide synthesis requires partnership or new investment"
        ]
    },
    "regulatory_landscape_2024": {
        "doc_id": "REG-2024-002",
        "title": "US FDA Regulatory Landscape 2024",
        "date": "2024-05-10",
        "category": "Regulatory",
        "summary": "FDA prioritizing rare disease treatments under accelerated approval pathways. 505(b)(2) applications show 75% approval rate for well-justified repurposing.",
        "key_points": [
            "505(b)(2) pathway ideal for new indication development",
            "Orphan drug designation provides 7-year exclusivity",
            "FDA open to real-world evidence for certain indications",
            "Pediatric extensions add 6 months exclusivity"
        ]
    },
    "competitor_analysis": {
        "doc_id": "COMP-2024-005",
        "title": "Competitive Intelligence Report",
        "date": "2024-08-15",
        "category": "Competitive Intelligence",
        "summary": "Major generics players focusing on biosimilars and specialty generics. Limited activity in repurposing space creates opportunity.",
        "key_points": [
            "Teva and Mylan heavily invested in biosimilar pipeline",
            "Dr. Reddy's and Sun Pharma active in complex generics",
            "Limited competition in anti-fibrotic repurposing",
            "Small biotechs dominating orphan disease space - acquisition targets?"
        ]
    }
}

WEB_SEARCH_RESULTS = {
    "ipf_guidelines": {
        "query": "idiopathic pulmonary fibrosis treatment guidelines",
        "results": [
            {
                "title": "ATS/ERS/JRS/ALAT Clinical Practice Guideline: IPF",
                "url": "https://www.thoracic.org/guidelines/ipf.pdf",
                "snippet": "Conditional recommendation for pirfenidone or nintedanib in mild-to-moderate IPF. Evidence supports slowing disease progression.",
                "source": "American Thoracic Society",
                "credibility": "High"
            },
            {
                "title": "IPF Patient Burden and Unmet Needs",
                "url": "https://pubmed.ncbi.nlm.nih.gov/example123",
                "snippet": "Median survival 3-5 years post-diagnosis. Current therapies expensive and require strict monitoring. Need for affordable options and improved tolerability.",
                "source": "PubMed",
                "credibility": "High"
            }
        ]
    },
    "sglt2_ckd": {
        "query": "SGLT2 inhibitors chronic kidney disease non-diabetic",
        "results": [
            {
                "title": "DAPA-CKD Trial Results",
                "url": "https://www.nejm.org/doi/dapa-ckd",
                "snippet": "Dapagliflozin reduced risk of kidney failure by 39% in patients with CKD regardless of diabetes status. Paradigm shift in CKD management.",
                "source": "New England Journal of Medicine",
                "credibility": "High"
            },
            {
                "title": "KDIGO 2024 Guidelines Update",
                "url": "https://kdigo.org/guidelines/ckd-2024",
                "snippet": "SGLT2 inhibitors now recommended as standard of care for CKD patients with eGFR >20, regardless of diabetes. Major market expansion opportunity.",
                "source": "KDIGO",
                "credibility": "High"
            }
        ]
    }
}
