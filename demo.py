"""
Demonstration script with 10+ strategic pharmaceutical queries
Run this to see the system in action with predefined queries
"""
from agents.master_agent import MasterAgent
import config
import time


# 10+ Strategic Queries for Pharmaceutical Innovation Discovery
STRATEGIC_QUERIES = [
    {
        "id": 1,
        "query": "Which respiratory diseases show low competition but high patient burden in India?",
        "context": "Market opportunity analysis focusing on underserved segments"
    },
    {
        "id": 2,
        "query": "What are the patent expiry dates for empagliflozin and what generic opportunities exist post-expiry?",
        "context": "IP landscape analysis for generic entry timing"
    },
    {
        "id": 3,
        "query": "Are there any ongoing clinical trials exploring pirfenidone for chronic kidney disease or NASH?",
        "context": "Repurposing opportunity identification"
    },
    {
        "id": 4,
        "query": "What is the export-import trend for metformin API from India to the US market?",
        "context": "Supply chain and trade analysis"
    },
    {
        "id": 5,
        "query": "What does our internal strategy prioritize for 2024 product innovation?",
        "context": "Alignment with company strategic priorities"
    },
    {
        "id": 6,
        "query": "What are the current treatment guidelines for idiopathic pulmonary fibrosis and what are the unmet needs?",
        "context": "Clinical guidelines and market gaps analysis"
    },
    {
        "id": 7,
        "query": "Analyze the market opportunity for SGLT2 inhibitors in non-diabetic chronic kidney disease",
        "context": "Emerging indication opportunity assessment"
    },
    {
        "id": 8,
        "query": "Which diabetes medications have patents expiring in the next 2-3 years with growing market demand?",
        "context": "Patent cliff opportunity identification"
    },
    {
        "id": 9,
        "query": "What new indications are being explored for metformin in active clinical trials?",
        "context": "Drug repurposing research trends"
    },
    {
        "id": 10,
        "query": "Compare competition levels and growth rates across neurology disease segments",
        "context": "Portfolio prioritization analysis"
    },
    {
        "id": 11,
        "query": "What is the Freedom-to-Operate status for pirfenidone and what white space opportunities exist?",
        "context": "IP strategy for innovative formulations"
    },
    {
        "id": 12,
        "query": "Analyze trade volumes and sourcing insights for semaglutide API across major markets",
        "context": "High-value molecule manufacturing opportunity"
    }
]


def run_demo_queries(max_queries: int = 3, generate_reports: bool = False):
    """
    Run demonstration queries through the system
    
    Args:
        max_queries: Maximum number of queries to run (default 3 for quick demo)
        generate_reports: Whether to generate PDF/Excel reports for each query
    """
    
    # Check API key
    if not config.OPENAI_API_KEY:
        print("\n❌ ERROR: OpenAI API key not configured!")
        print("Please set your OPENAI_API_KEY in the .env file\n")
        return
    
    print("\n" + "="*80)
    print("🧬 PHARMACEUTICAL INNOVATION AI - STRATEGIC QUERIES DEMONSTRATION")
    print("="*80)
    print(f"\nRunning {min(max_queries, len(STRATEGIC_QUERIES))} strategic queries...")
    print(f"Report generation: {'ENABLED' if generate_reports else 'DISABLED'}")
    print("="*80 + "\n")
    
    master_agent = MasterAgent()
    results = []
    
    for i, query_info in enumerate(STRATEGIC_QUERIES[:max_queries], 1):
        print(f"\n{'#'*80}")
        print(f"# QUERY {i}/{min(max_queries, len(STRATEGIC_QUERIES))}")
        print(f"{'#'*80}\n")
        print(f"Context: {query_info['context']}")
        print(f"Query: {query_info['query']}\n")
        
        try:
            result = master_agent.process_query(
                query_info['query'], 
                generate_report=generate_reports
            )
            results.append({
                "query_info": query_info,
                "result": result
            })
            
            # Display synthesized response
            print("\n" + "-"*80)
            print("📋 KEY INSIGHTS")
            print("-"*80 + "\n")
            # Display first 500 characters of response
            response = result["synthesized_response"]
            if len(response) > 500:
                print(response[:500] + "...\n[Response truncated for demo]")
            else:
                print(response)
            print("\n" + "-"*80 + "\n")
            
            # Small delay between queries
            if i < min(max_queries, len(STRATEGIC_QUERIES)):
                time.sleep(2)
                
        except Exception as e:
            print(f"\n❌ Error processing query: {str(e)}\n")
    
    # Summary
    print("\n" + "="*80)
    print("📊 DEMONSTRATION SUMMARY")
    print("="*80)
    print(f"\nTotal queries processed: {len(results)}")
    print(f"Successful: {len([r for r in results if 'synthesized_response' in r['result']])}")
    
    if generate_reports:
        print("\n📄 Reports generated in the 'reports' directory")
    
    print("\n" + "="*80)
    print("✅ Demonstration Complete!")
    print("="*80 + "\n")
    
    return results


def list_all_queries():
    """Display all available strategic queries"""
    print("\n" + "="*80)
    print("📝 ALL STRATEGIC QUERIES")
    print("="*80 + "\n")
    
    for query_info in STRATEGIC_QUERIES:
        print(f"\n{query_info['id']:2d}. {query_info['query']}")
        print(f"    Context: {query_info['context']}")
    
    print("\n" + "="*80 + "\n")


if __name__ == "__main__":
    import sys
    
    # Parse command line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] == "list":
            list_all_queries()
        elif sys.argv[1] == "all":
            # Run all queries with reports
            run_demo_queries(max_queries=len(STRATEGIC_QUERIES), generate_reports=True)
        elif sys.argv[1].isdigit():
            # Run specific number of queries
            num_queries = int(sys.argv[1])
            gen_reports = "report" in sys.argv
            run_demo_queries(max_queries=num_queries, generate_reports=gen_reports)
        else:
            print("Usage:")
            print("  python demo.py          - Run 3 sample queries (no reports)")
            print("  python demo.py list     - List all available queries")
            print("  python demo.py 5        - Run first 5 queries")
            print("  python demo.py 5 report - Run first 5 queries with reports")
            print("  python demo.py all      - Run all queries with reports")
    else:
        # Default: run 3 queries without reports
        run_demo_queries(max_queries=3, generate_reports=False)
