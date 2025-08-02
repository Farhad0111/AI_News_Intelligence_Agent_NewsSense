"""
Fact Checker Agent - Verifies claims using web search and simple analysis
"""
import requests
from typing import List, Dict, Any
from simple_models import (
    FactCheckRequest, FactCheckResponse, FactCheckSource, AgentType
)
from agents.base_agent import BaseAgent
from config import TAVILY_API_KEY

class FactCheckerAgent(BaseAgent):
    """Agent for fact-checking claims using RAG and web search"""
    
    def __init__(self):
        super().__init__(AgentType.FACT_CHECKER)
        self.tavily_api_key = TAVILY_API_KEY
        self.mock_sources = self._create_mock_sources()
    
    def _create_mock_sources(self) -> List[Dict[str, Any]]:
        """Create mock fact-check sources for demonstration"""
        return [
            {
                "title": "Apple and OpenAI Partnership Rumors Analyzed",
                "url": "https://example.com/apple-openai-analysis",
                "snippet": "While there have been ongoing discussions between Apple and OpenAI, no official partnership has been announced. Sources close to both companies suggest talks are in early stages.",
                "credibility_score": 0.85
            },
            {
                "title": "Tech Industry Partnerships Tracker",
                "url": "https://example.com/tech-partnerships",
                "snippet": "No confirmed partnership between Apple and OpenAI as of August 2025. Previous rumors have been largely speculative based on industry insider reports.",
                "credibility_score": 0.78
            },
            {
                "title": "AI Company Acquisitions and Partnerships 2025",
                "url": "https://example.com/ai-partnerships-2025",
                "snippet": "Major tech companies continue to explore AI partnerships. Apple has been particularly secretive about its AI strategy, leading to speculation about potential collaborations.",
                "credibility_score": 0.70
            }
        ]
    
    def search_sources(self, claim: str, max_sources: int = 5) -> List[Dict[str, Any]]:
        """Search for sources related to the claim"""
        
        if self.tavily_api_key and self.tavily_api_key != "your_tavily_api_key_here":
            try:
                # Real Tavily API call
                headers = {
                    "Authorization": f"Bearer {self.tavily_api_key}",
                    "Content-Type": "application/json"
                }
                
                payload = {
                    "query": claim,
                    "max_results": max_sources,
                    "include_answer": True,
                    "include_raw_content": False
                }
                
                response = requests.post(
                    "https://api.tavily.com/search",
                    headers=headers,
                    json=payload
                )
                
                if response.status_code == 200:
                    results = response.json().get("results", [])
                    return [
                        {
                            "title": result.get("title", ""),
                            "url": result.get("url", ""),
                            "snippet": result.get("content", ""),
                            "credibility_score": result.get("score", 0.5)
                        }
                        for result in results
                    ]
            except Exception as e:
                print(f"Tavily API error: {e}, falling back to mock data")
        
        # Filter mock sources based on claim keywords
        claim_lower = claim.lower()
        relevant_sources = []
        
        for source in self.mock_sources:
            if any(keyword in source['snippet'].lower() for keyword in claim_lower.split()):
                relevant_sources.append(source)
        
        return relevant_sources[:max_sources]
    
    def analyze_sources(self, claim: str, sources: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze sources to determine claim validity using keyword-based heuristics"""
        if not sources:
            return {
                "verdict": "Unverified",
                "confidence": 0.3,
                "explanation": "No sources found to verify the claim."
            }
        
        try:
            # Keywords for different verdicts
            true_keywords = ['confirm', 'confirmed', 'true', 'yes', 'official', 'announced', 'verified', 'accurate']
            false_keywords = ['false', 'no', 'deny', 'denied', 'rumor', 'speculation', 'incorrect', 'wrong', 'fake']
            partial_keywords = ['partially', 'some', 'mixed', 'limited', 'unclear', 'disputed']
            
            claim_lower = claim.lower()
            sources_text = " ".join([s.get('snippet', '') + " " + s.get('title', '') for s in sources]).lower()
            
            # Count keyword matches
            true_count = sum(1 for keyword in true_keywords if keyword in sources_text)
            false_count = sum(1 for keyword in false_keywords if keyword in sources_text)
            partial_count = sum(1 for keyword in partial_keywords if keyword in sources_text)
            
            # Simple heuristic based on keyword counts
            total_keywords = true_count + false_count + partial_count
            
            if total_keywords == 0:
                verdict = "Unverified"
                confidence = 0.4
                explanation = "Sources do not contain clear indicators of claim validity."
            elif true_count > false_count and true_count > partial_count:
                verdict = "True"
                confidence = min(0.8, 0.5 + (true_count / len(sources)) * 0.3)
                explanation = f"Sources contain {true_count} indicators supporting the claim."
            elif false_count > true_count and false_count > partial_count:
                verdict = "False"
                confidence = min(0.8, 0.5 + (false_count / len(sources)) * 0.3)
                explanation = f"Sources contain {false_count} indicators contradicting the claim."
            elif partial_count > 0:
                verdict = "Partially True"
                confidence = 0.6
                explanation = "Sources suggest the claim may be partially accurate or contested."
            else:
                verdict = "Unverified"
                confidence = 0.5
                explanation = "Mixed indicators found in sources, unable to determine clear verdict."
            
            return {
                "verdict": verdict,
                "confidence": confidence,
                "explanation": explanation
            }
            
        except Exception as e:
            print(f"Error analyzing sources: {e}")
            return {
                "verdict": "Unverified",
                "confidence": 0.3,
                "explanation": f"Error during source analysis: {str(e)}"
            }
    
    def categorize_sources(self, sources: List[Dict[str, Any]], verdict: str) -> tuple[List[FactCheckSource], List[FactCheckSource]]:
        """Categorize sources as supporting or contradicting based on verdict"""
        supporting_sources = []
        contradicting_sources = []
        
        for source in sources:
            snippet_lower = source['snippet'].lower()
            
            # Simple heuristic to categorize sources
            if verdict.lower() == "true":
                # If claim is true, sources mentioning confirmation support it
                if any(word in snippet_lower for word in ['confirm', 'true', 'yes', 'official', 'announced']):
                    supporting_sources.append(self._convert_to_fact_check_source(source))
                else:
                    contradicting_sources.append(self._convert_to_fact_check_source(source))
            elif verdict.lower() == "false":
                # If claim is false, sources mentioning denial support the verdict
                if any(word in snippet_lower for word in ['no', 'false', 'deny', 'rumor', 'speculation']):
                    supporting_sources.append(self._convert_to_fact_check_source(source))
                else:
                    contradicting_sources.append(self._convert_to_fact_check_source(source))
            else:
                # For partially true or unverified, distribute sources
                if len(supporting_sources) <= len(contradicting_sources):
                    supporting_sources.append(self._convert_to_fact_check_source(source))
                else:
                    contradicting_sources.append(self._convert_to_fact_check_source(source))
        
        return supporting_sources, contradicting_sources
    
    def _convert_to_fact_check_source(self, source: Dict[str, Any]) -> FactCheckSource:
        """Convert source dict to FactCheckSource model"""
        return FactCheckSource(
            title=source.get('title', ''),
            url=source.get('url', ''),
            snippet=source.get('snippet', ''),
            credibility_score=source.get('credibility_score', 0.5)
        )
    
    def process(self, request: FactCheckRequest) -> FactCheckResponse:
        """Process fact-check request"""
        
        def _process():
            # Search for relevant sources
            sources = self.search_sources(request.claim, request.sources_limit)
            
            # Analyze sources to determine claim validity
            analysis = self.analyze_sources(request.claim, sources)
            
            # Categorize sources
            supporting_sources, contradicting_sources = self.categorize_sources(
                sources, analysis['verdict']
            )
            
            return FactCheckResponse(
                claim=request.claim,
                verdict=analysis['verdict'],
                confidence_score=analysis['confidence'],
                supporting_sources=supporting_sources,
                contradicting_sources=contradicting_sources,
                summary=analysis['explanation']
            )
        
        return self.execute_with_logging(
            action="fact_check_claim",
            input_data={
                "claim": request.claim,
                "sources_limit": request.sources_limit
            },
            func=_process
        )
