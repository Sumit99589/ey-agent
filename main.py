"""
Main entry point for the Pharmaceutical Innovation AI Agent System
"""
import sys
import os

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agents.master_agent import MasterAgent
import config


def main():
    """Main function to run the AI agent system"""
    
    # Check if OpenAI API key is configured
    if not config.OPENAI_API_KEY:
        print("\n❌ ERROR: OpenAI API key not configured!")
        print("Please set your OPENAI_API_KEY in the .env file")
        print("\nSteps:")
        print("1. Copy .env.example to .env")
        print("2. Add your OpenAI API key to the .env file")
        print("3. Run the application again\n")
        return
    
    # Initialize and run the master agent
    master_agent = MasterAgent()
    
    # Check if running in batch mode with a query
    if len(sys.argv) > 1:
        # Batch mode: process single query
        query = " ".join(sys.argv[1:])
        result = master_agent.process_query(query, generate_report=True)
        
        # Display result
        print("\n" + "="*80)
        print("📋 SYNTHESIZED INTELLIGENCE")
        print("="*80 + "\n")
        print(result["synthesized_response"])
        print("\n" + "="*80 + "\n")
        
        # Show report info
        if result.get("report_info"):
            report_info = result["report_info"]
            if "pdf_filepath" in report_info:
                print(f"📄 PDF Report: {report_info['pdf_filepath']}")
            if "excel_filepath" in report_info:
                print(f"📊 Excel Report: {report_info['excel_filepath']}")
            print()
    else:
        # Interactive mode
        master_agent.interactive_session()


if __name__ == "__main__":
    main()
