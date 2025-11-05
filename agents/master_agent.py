"""
Master Agent - Conversation Orchestrator
Interprets queries, delegates to worker agents, and synthesizes responses
"""
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
import config
from agents.worker_agents import (
    IQVIAInsightsAgent,
    EXIMTrendsAgent,
    PatentLandscapeAgent,
    ClinicalTrialsAgent,
    InternalKnowledgeAgent,
    WebIntelligenceAgent
)
from agents.report_agent import ReportGeneratorAgent
import json
from typing import List, Dict


class MasterAgent:
    """Master orchestrator that coordinates all worker agents"""
    
    def __init__(self):
        self.name = "Master Agent"
        self.llm = ChatOpenAI(
            model=config.MODEL_NAME,
            temperature=config.TEMPERATURE,
            max_tokens=config.MAX_TOKENS,
            openai_api_key=config.OPENAI_API_KEY
        )
        
        # Initialize worker agents
        self.iqvia_agent = IQVIAInsightsAgent()
        self.exim_agent = EXIMTrendsAgent()
        self.patent_agent = PatentLandscapeAgent()
        self.trials_agent = ClinicalTrialsAgent()
        self.internal_agent = InternalKnowledgeAgent()
        self.web_agent = WebIntelligenceAgent()
        self.report_agent = ReportGeneratorAgent()
        
        self.agent_map = {
            "iqvia": self.iqvia_agent,
            "exim": self.exim_agent,
            "patent": self.patent_agent,
            "trials": self.trials_agent,
            "internal": self.internal_agent,
            "web": self.web_agent
        }
    
    def interpret_query(self, user_query: str) -> Dict:
        """Interpret user query and determine which agents to invoke"""
        
        system_prompt = """You are an intelligent query analyzer for a pharmaceutical innovation discovery system.
        
        Analyze the user's query and determine which specialized agents should be invoked to answer it.
        
        Available agents:
        1. IQVIA - Market size, growth trends, competition, therapy areas, disease landscapes
        2. EXIM - Export-import data, trade volumes, sourcing insights, API/formulation trade
        3. Patent - Patent landscape, FTO analysis, patent expiry, white space opportunities
        4. Trials - Clinical trials, trial phases, sponsors, indications being explored
        5. Internal - Company strategy, manufacturing capabilities, field insights, competitive intelligence
        6. Web - Guidelines, publications, current news, patient perspectives
        
        For the given query, determine:
        1. Which agents should be invoked (can be multiple)
        2. What specific information each agent should focus on
        3. The priority/sequence of agent invocation
        
        Return your analysis in JSON format:
        {
            "agents_to_invoke": ["agent1", "agent2", ...],
            "focus_areas": {
                "agent1": "specific focus for this agent",
                "agent2": "specific focus for this agent"
            },
            "query_intent": "brief description of what user wants to know",
            "requires_synthesis": true/false
        }
        """
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"User Query: {user_query}")
        ]
        
        response = self.llm.invoke(messages)
        
        # Parse the LLM response
        try:
            # Extract JSON from response
            content = response.content
            # Find JSON in response
            start_idx = content.find('{')
            end_idx = content.rfind('}') + 1
            if start_idx != -1 and end_idx > start_idx:
                json_str = content[start_idx:end_idx]
                interpretation = json.loads(json_str)
            else:
                # Fallback: invoke all agents
                interpretation = {
                    "agents_to_invoke": ["iqvia", "patent", "trials", "internal", "web"],
                    "focus_areas": {},
                    "query_intent": user_query,
                    "requires_synthesis": True
                }
        except:
            # Fallback interpretation
            interpretation = {
                "agents_to_invoke": ["iqvia", "patent", "trials", "internal", "web"],
                "focus_areas": {},
                "query_intent": user_query,
                "requires_synthesis": True
            }
        
        return interpretation
    
    def invoke_agents(self, user_query: str, interpretation: Dict) -> List[Dict]:
        """Invoke the appropriate worker agents based on interpretation"""
        
        agents_to_invoke = interpretation.get("agents_to_invoke", [])
        agent_responses = []
        
        print(f"\n🔍 Invoking {len(agents_to_invoke)} specialized agents...\n")
        
        for agent_key in agents_to_invoke:
            if agent_key in self.agent_map:
                agent = self.agent_map[agent_key]
                print(f"  ➤ Querying {agent.name}...")
                
                try:
                    response = agent.query(user_query)
                    agent_responses.append(response)
                    print(f"    ✓ {agent.name} completed")
                except Exception as e:
                    print(f"    ✗ {agent.name} error: {str(e)}")
                    agent_responses.append({
                        "agent": agent.name,
                        "error": str(e),
                        "analysis": f"Error occurred while querying {agent.name}"
                    })
        
        return agent_responses
    
    def synthesize_response(self, user_query: str, agent_responses: List[Dict], interpretation: Dict) -> str:
        """Synthesize responses from multiple agents into a coherent answer"""
        
        system_prompt = """You are a pharmaceutical innovation analyst synthesizing insights from multiple data sources.
        
        Your task is to create a comprehensive, well-structured response that:
        1. Directly answers the user's question
        2. Integrates insights from all relevant agents
        3. Highlights key findings and opportunities
        4. Provides actionable recommendations
        5. Cites sources appropriately
        
        Format your response with clear sections and bullet points for readability.
        Include specific data points, metrics, and references where available.
        """
        
        # Prepare agent insights summary
        insights_summary = ""
        for response in agent_responses:
            agent_name = response.get('agent', 'Unknown')
            analysis = response.get('analysis', 'No analysis available')
            insights_summary += f"\n\n=== {agent_name} ===\n{analysis}"
        
        user_message = f"""
        User Query: {user_query}
        
        Query Intent: {interpretation.get('query_intent', 'Not specified')}
        
        Agent Insights:
        {insights_summary}
        
        Please synthesize these insights into a comprehensive, actionable response.
        """
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_message)
        ]
        
        response = self.llm.invoke(messages)
        return response.content
    
    def process_query(self, user_query: str, generate_report: bool = True) -> Dict:
        """Main method to process a user query end-to-end"""
        
        print(f"\n{'='*80}")
        print(f"🤖 Master Agent Processing Query")
        print(f"{'='*80}")
        print(f"\nQuery: {user_query}\n")
        
        # Step 1: Interpret the query
        print("📊 Step 1: Interpreting query and planning agent invocation...")
        interpretation = self.interpret_query(user_query)
        print(f"   Intent: {interpretation.get('query_intent', 'Unknown')}")
        print(f"   Agents to invoke: {', '.join(interpretation.get('agents_to_invoke', []))}")
        
        # Step 2: Invoke worker agents
        print(f"\n📊 Step 2: Gathering intelligence from worker agents...")
        agent_responses = self.invoke_agents(user_query, interpretation)
        
        # Step 3: Synthesize response
        print(f"\n📊 Step 3: Synthesizing insights...")
        synthesized_response = self.synthesize_response(user_query, agent_responses, interpretation)
        
        # Step 4: Generate report if requested
        report_info = None
        if generate_report:
            print(f"\n📊 Step 4: Generating reports...")
            report_result = self.report_agent.generate_report(
                query=user_query,
                agent_responses=agent_responses,
                summary=synthesized_response,
                format="both"
            )
            report_info = report_result
            if report_result.get("status") == "success":
                print(f"   ✓ {report_result.get('message')}")
        
        print(f"\n{'='*80}")
        print(f"✅ Query Processing Complete")
        print(f"{'='*80}\n")
        
        return {
            "query": user_query,
            "interpretation": interpretation,
            "agent_responses": agent_responses,
            "synthesized_response": synthesized_response,
            "report_info": report_info
        }
    
    def interactive_session(self):
        """Run an interactive session with the user"""
        
        print("\n" + "="*80)
        print("🧬 PHARMACEUTICAL INNOVATION AI AGENT SYSTEM")
        print("="*80)
        print("\nWelcome! I'm your AI assistant for pharmaceutical innovation discovery.")
        print("I can help you explore:")
        print("  • Market opportunities and trends")
        print("  • Patent landscapes and IP strategy")
        print("  • Clinical trial intelligence")
        print("  • Export-import trade analysis")
        print("  • Internal knowledge and strategy")
        print("  • Current guidelines and research")
        print("\nType 'quit' or 'exit' to end the session.")
        print("Type 'examples' to see sample queries.")
        print("="*80 + "\n")
        
        while True:
            user_input = input("💬 Your Query: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Thank you for using the Pharmaceutical Innovation AI Agent System!")
                break
            
            if user_input.lower() == 'examples':
                self.show_examples()
                continue
            
            if not user_input:
                print("⚠️  Please enter a valid query.\n")
                continue
            
            # Ask about report generation
            gen_report = input("📄 Generate PDF/Excel reports? (y/n, default=y): ").strip().lower()
            generate_report = gen_report != 'n'
            
            # Process the query
            try:
                result = self.process_query(user_input, generate_report=generate_report)
                
                # Display synthesized response
                print("\n" + "="*80)
                print("📋 SYNTHESIZED INTELLIGENCE")
                print("="*80 + "\n")
                print(result["synthesized_response"])
                print("\n" + "="*80 + "\n")
                
                # Show report locations
                if generate_report and result.get("report_info"):
                    report_info = result["report_info"]
                    if "pdf_filepath" in report_info:
                        print(f"📄 PDF Report: {report_info['pdf_filepath']}")
                    if "excel_filepath" in report_info:
                        print(f"📊 Excel Report: {report_info['excel_filepath']}")
                    print()
                
            except Exception as e:
                print(f"\n❌ Error processing query: {str(e)}\n")
    
    def show_examples(self):
        """Show example queries"""
        examples = [
            "Which respiratory diseases show low competition but high patient burden in India?",
            "What are the patent expiry dates for empagliflozin and what opportunities exist?",
            "Are there any ongoing clinical trials for pirfenidone in kidney disease?",
            "What is the export-import trend for metformin API from India to US?",
            "What does our internal strategy say about respiratory disease focus?",
            "What are the current treatment guidelines for idiopathic pulmonary fibrosis?",
            "Analyze the market opportunity for SGLT2 inhibitors in non-diabetic CKD",
            "Which molecules have patent expiry in the next 2 years with growing markets?",
            "What new indications are being explored for metformin in clinical trials?",
            "Compare competition levels across cardiovascular disease segments"
        ]
        
        print("\n" + "="*80)
        print("📝 EXAMPLE QUERIES")
        print("="*80 + "\n")
        for i, example in enumerate(examples, 1):
            print(f"{i:2d}. {example}")
        print("\n" + "="*80 + "\n")
