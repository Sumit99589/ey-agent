"""
Worker Agents for the Pharmaceutical Innovation AI System
Each agent specializes in a specific domain and returns structured information
"""
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
import config
from mock_data.iqvia_data import IQVIA_MARKET_DATA, INDIA_MARKET_DATA
from mock_data.exim_data import EXIM_DATA
from mock_data.patent_data import PATENT_DATA
from mock_data.clinical_trials_data import CLINICAL_TRIALS_DATA
from mock_data.internal_knowledge import INTERNAL_DOCS, WEB_SEARCH_RESULTS
import json


class BaseAgent:
    """Base class for all worker agents"""
    
    def __init__(self):
        self.llm = ChatOpenAI(
            model=config.MODEL_NAME,
            temperature=config.TEMPERATURE,
            max_tokens=config.MAX_TOKENS,
            openai_api_key=config.OPENAI_API_KEY
        )
    
    def format_response(self, data, context):
        """Format the response using LLM"""
        return data


class IQVIAInsightsAgent(BaseAgent):
    """Agent for querying IQVIA market intelligence data"""
    
    def __init__(self):
        super().__init__()
        self.name = "IQVIA Insights Agent"
    
    def query(self, user_query: str) -> dict:
        """Query IQVIA data based on user request"""
        
        # Determine which therapy area or market is being queried
        query_lower = user_query.lower()
        
        # Search for relevant therapy areas
        relevant_data = {}
        
        for therapy, data in IQVIA_MARKET_DATA.items():
            if therapy in query_lower or data["therapy_area"].lower() in query_lower:
                relevant_data[therapy] = data
        
        # Check for India-specific queries
        india_data = None
        if "india" in query_lower:
            india_data = INDIA_MARKET_DATA
        
        # Check for specific criteria
        if "low competition" in query_lower or "unmet need" in query_lower:
            # Filter for low competition diseases
            filtered_data = {}
            for therapy, data in IQVIA_MARKET_DATA.items():
                low_comp_diseases = [d for d in data["top_diseases"] if d["competition"] in ["Low", "Medium"]]
                if low_comp_diseases:
                    filtered_data[therapy] = {
                        **data,
                        "top_diseases": low_comp_diseases
                    }
            relevant_data = filtered_data if filtered_data else relevant_data
        
        # If no specific match, return all data
        if not relevant_data:
            relevant_data = IQVIA_MARKET_DATA
        
        # Use LLM to generate insights
        prompt = f"""
        Based on the following IQVIA market data, provide insights for this query: {user_query}
        
        Data: {json.dumps(relevant_data, indent=2)}
        India Market Data: {json.dumps(india_data, indent=2) if india_data else 'Not requested'}
        
        Provide a structured analysis including:
        1. Market size and growth trends
        2. Competition analysis
        3. Unmet needs and opportunities
        4. Key recommendations
        
        Format as clear, bullet-pointed insights.
        """
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        
        return {
            "agent": self.name,
            "raw_data": relevant_data,
            "india_data": india_data,
            "analysis": response.content,
            "sources": ["IQVIA Market Intelligence Database"]
        }


class EXIMTrendsAgent(BaseAgent):
    """Agent for analyzing export-import trends"""
    
    def __init__(self):
        super().__init__()
        self.name = "EXIM Trends Agent"
    
    def query(self, user_query: str) -> dict:
        """Query EXIM data for trade intelligence"""
        
        query_lower = user_query.lower()
        relevant_data = {}
        
        # Search for molecules in query
        for molecule, data in EXIM_DATA.items():
            if molecule.lower() in query_lower or data["molecule"].lower() in query_lower:
                relevant_data[molecule] = data
        
        # If no specific molecule, check for general queries
        if not relevant_data and ("export" in query_lower or "import" in query_lower or "trade" in query_lower):
            relevant_data = EXIM_DATA
        
        if not relevant_data:
            return {
                "agent": self.name,
                "raw_data": {},
                "analysis": "No EXIM data found for the specified molecule. Please provide a specific molecule name.",
                "sources": ["Global Trade Intelligence Database"]
            }
        
        prompt = f"""
        Analyze the following export-import trade data for this query: {user_query}
        
        Data: {json.dumps(relevant_data, indent=2)}
        
        Provide analysis including:
        1. Export-import volumes and values
        2. Key source and destination markets
        3. Trade trends and patterns
        4. Sourcing insights and opportunities
        5. Import dependency analysis
        
        Present as structured insights with key metrics highlighted.
        """
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        
        return {
            "agent": self.name,
            "raw_data": relevant_data,
            "analysis": response.content,
            "sources": ["Global Trade Intelligence", "Customs Data Analytics"]
        }


class PatentLandscapeAgent(BaseAgent):
    """Agent for patent landscape analysis"""
    
    def __init__(self):
        super().__init__()
        self.name = "Patent Landscape Agent"
    
    def query(self, user_query: str) -> dict:
        """Query patent databases"""
        
        query_lower = user_query.lower()
        relevant_data = {}
        
        # Search for molecules
        for molecule, data in PATENT_DATA.items():
            if molecule.lower() in query_lower:
                relevant_data[molecule] = data
        
        if not relevant_data:
            return {
                "agent": self.name,
                "raw_data": {},
                "analysis": "No patent data found for the specified molecule. Please provide a specific molecule name.",
                "sources": ["USPTO", "EPO", "WIPO"]
            }
        
        prompt = f"""
        Analyze the patent landscape for this query: {user_query}
        
        Patent Data: {json.dumps(relevant_data, indent=2)}
        
        Provide comprehensive patent analysis:
        1. Active patents and expiry timelines
        2. Freedom-to-operate (FTO) assessment
        3. White space opportunities
        4. Competitive patent filing analysis
        5. Recommendations for IP strategy
        
        Highlight any generic opportunities or patent cliffs.
        """
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        
        return {
            "agent": self.name,
            "raw_data": relevant_data,
            "analysis": response.content,
            "sources": ["USPTO", "European Patent Office", "WIPO Database"]
        }


class ClinicalTrialsAgent(BaseAgent):
    """Agent for clinical trials intelligence"""
    
    def __init__(self):
        super().__init__()
        self.name = "Clinical Trials Agent"
    
    def query(self, user_query: str) -> dict:
        """Query clinical trials databases"""
        
        query_lower = user_query.lower()
        relevant_data = {}
        
        # Search for molecules
        for molecule, data in CLINICAL_TRIALS_DATA.items():
            if molecule.lower() in query_lower:
                relevant_data[molecule] = data
        
        if not relevant_data:
            # Check for disease/indication queries
            for molecule, data in CLINICAL_TRIALS_DATA.items():
                for trial in data.get("active_trials", []):
                    if any(term in trial["indication"].lower() for term in query_lower.split()):
                        relevant_data[molecule] = data
                        break
        
        if not relevant_data:
            return {
                "agent": self.name,
                "raw_data": {},
                "analysis": "No clinical trials data found for the query. Please specify a molecule or indication.",
                "sources": ["ClinicalTrials.gov", "WHO ICTRP"]
            }
        
        prompt = f"""
        Analyze clinical trials data for this query: {user_query}
        
        Trials Data: {json.dumps(relevant_data, indent=2)}
        
        Provide comprehensive analysis:
        1. Overview of active and completed trials
        2. Trial phases and status
        3. Sponsor analysis (academic vs industry)
        4. Indication distribution and trends
        5. Emerging opportunities (new indications being explored)
        6. Competitive landscape from trial activity
        
        Highlight any novel indications or combinations being investigated.
        """
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        
        return {
            "agent": self.name,
            "raw_data": relevant_data,
            "analysis": response.content,
            "sources": ["ClinicalTrials.gov", "WHO International Clinical Trials Registry"]
        }


class InternalKnowledgeAgent(BaseAgent):
    """Agent for internal company knowledge"""
    
    def __init__(self):
        super().__init__()
        self.name = "Internal Knowledge Agent"
    
    def query(self, user_query: str) -> dict:
        """Query internal documents and knowledge base"""
        
        query_lower = user_query.lower()
        relevant_docs = {}
        
        # Search internal documents
        for doc_id, doc in INTERNAL_DOCS.items():
            # Check if query matches document category or content
            if (any(term in doc["title"].lower() for term in query_lower.split()) or
                any(term in doc["category"].lower() for term in query_lower.split()) or
                any(term in doc["summary"].lower() for term in query_lower.split())):
                relevant_docs[doc_id] = doc
        
        if not relevant_docs:
            # Return all strategic documents if no specific match
            relevant_docs = {k: v for k, v in INTERNAL_DOCS.items() if v["category"] in ["Strategy", "Market Intelligence"]}
        
        prompt = f"""
        Based on internal company documents, provide insights for: {user_query}
        
        Internal Documents: {json.dumps(relevant_docs, indent=2)}
        
        Summarize:
        1. Key strategic priorities
        2. Relevant field insights
        3. Manufacturing capabilities alignment
        4. Regulatory considerations
        5. Competitive positioning
        6. Recommendations based on internal knowledge
        
        Connect the internal context to the user's query.
        """
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        
        return {
            "agent": self.name,
            "raw_data": relevant_docs,
            "analysis": response.content,
            "sources": ["Internal Strategy Documents", "Field Intelligence Reports", "Manufacturing Assessments"]
        }


class WebIntelligenceAgent(BaseAgent):
    """Agent for web search and real-time intelligence"""
    
    def __init__(self):
        super().__init__()
        self.name = "Web Intelligence Agent"
    
    def query(self, user_query: str) -> dict:
        """Perform web search for current information"""
        
        query_lower = user_query.lower()
        
        # Simulate web search based on keywords
        relevant_results = {}
        
        for search_key, search_data in WEB_SEARCH_RESULTS.items():
            # Check if query matches any search results
            if any(term in search_data["query"] for term in query_lower.split()):
                relevant_results[search_key] = search_data
        
        # Default results for common queries
        if not relevant_results:
            relevant_results = {
                "general": {
                    "query": user_query,
                    "results": [
                        {
                            "title": "Pharmaceutical Innovation Trends 2024",
                            "url": "https://www.pharmaceutical-journal.com/trends-2024",
                            "snippet": "Drug repurposing gaining momentum as cost-effective innovation strategy. Focus on orphan diseases and unmet medical needs.",
                            "source": "Pharmaceutical Journal",
                            "credibility": "High"
                        }
                    ]
                }
            }
        
        prompt = f"""
        Based on web search results, provide intelligence for: {user_query}
        
        Search Results: {json.dumps(relevant_results, indent=2)}
        
        Synthesize findings:
        1. Key insights from credible sources
        2. Current guidelines and standards
        3. Market trends and news
        4. Patient perspectives (if available)
        5. Expert opinions and recommendations
        
        Provide hyperlinked references and cite sources clearly.
        """
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        
        return {
            "agent": self.name,
            "raw_data": relevant_results,
            "analysis": response.content,
            "sources": ["PubMed", "Clinical Guidelines", "Medical News", "Patient Forums"]
        }
