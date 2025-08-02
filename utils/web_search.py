"""
Web Search Tool for NewsSense
"""
import requests
from typing import List, Dict, Any, Optional
from config import TAVILY_API_KEY

class WebSearchTool:
    """Tool for web searching using Tavily API"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or TAVILY_API_KEY
        self.base_url = "https://api.tavily.com/search"
    
    def search(self, query: str, max_results: int = 10, include_domains: Optional[List[str]] = None, 
               exclude_domains: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        """
        Search the web for relevant information
        
        Args:
            query: Search query
            max_results: Maximum number of results to return
            include_domains: List of domains to include in search
            exclude_domains: List of domains to exclude from search
            
        Returns:
            List of search results with title, url, content, and score
        """
        
        if not self.api_key or self.api_key == "your_tavily_api_key_here":
            return self._mock_search_results(query, max_results)
        
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "query": query,
                "max_results": max_results,
                "include_answer": True,
                "include_raw_content": False,
                "include_images": False
            }
            
            if include_domains:
                payload["include_domains"] = include_domains
            if exclude_domains:
                payload["exclude_domains"] = exclude_domains
            
            response = requests.post(self.base_url, headers=headers, json=payload)
            
            if response.status_code == 200:
                results = response.json().get("results", [])
                return [
                    {
                        "title": result.get("title", ""),
                        "url": result.get("url", ""),
                        "content": result.get("content", ""),
                        "score": result.get("score", 0.5),
                        "published_date": result.get("published_date")
                    }
                    for result in results
                ]
            else:
                print(f"Tavily API error: {response.status_code} - {response.text}")
                return self._mock_search_results(query, max_results)
                
        except Exception as e:
            print(f"Web search error: {e}")
            return self._mock_search_results(query, max_results)
    
    def _mock_search_results(self, query: str, max_results: int) -> List[Dict[str, Any]]:
        """Return mock search results for testing"""
        query_lower = query.lower()
        
        # AI and technology related mock results
        if any(term in query_lower for term in ['ai', 'artificial intelligence', 'openai', 'gpt', 'meta', 'technology']):
            return [
                {
                    "title": "Latest AI Developments in 2025",
                    "url": "https://example.com/ai-developments-2025",
                    "content": "Recent breakthroughs in artificial intelligence continue to reshape the technology landscape. Major companies are investing heavily in AI research and development.",
                    "score": 0.95,
                    "published_date": "2025-08-01"
                },
                {
                    "title": "OpenAI and Meta Compete in AI Race",
                    "url": "https://example.com/ai-competition",
                    "content": "The competition between tech giants intensifies as they race to develop more advanced AI models. OpenAI and Meta are leading the charge with significant investments.",
                    "score": 0.88,
                    "published_date": "2025-07-31"
                }
            ][:max_results]
        
        # Apple and OpenAI partnership related
        elif any(term in query_lower for term in ['apple', 'openai partnership', 'apple openai']):
            return [
                {
                    "title": "Apple-OpenAI Partnership Rumors Continue",
                    "url": "https://example.com/apple-openai-rumors",
                    "content": "Speculation about a potential partnership between Apple and OpenAI continues, though no official announcement has been made. Industry insiders suggest ongoing discussions.",
                    "score": 0.82,
                    "published_date": "2025-07-30"
                },
                {
                    "title": "Apple's AI Strategy Remains Secretive",
                    "url": "https://example.com/apple-ai-strategy",
                    "content": "Apple maintains its characteristically secretive approach to AI development, leading to increased speculation about potential partnerships and acquisitions.",
                    "score": 0.75,
                    "published_date": "2025-07-29"
                }
            ][:max_results]
        
        # General news
        else:
            return [
                {
                    "title": f"Latest News About {query}",
                    "url": f"https://example.com/news-{query.replace(' ', '-').lower()}",
                    "content": f"Recent developments and updates regarding {query}. This is a mock result for demonstration purposes.",
                    "score": 0.70,
                    "published_date": "2025-08-01"
                },
                {
                    "title": f"Analysis: {query} Trends and Insights",
                    "url": f"https://example.com/analysis-{query.replace(' ', '-').lower()}",
                    "content": f"In-depth analysis of current trends and insights related to {query}. Mock content for testing purposes.",
                    "score": 0.65,
                    "published_date": "2025-07-31"
                }
            ][:max_results]
    
    def search_news_sources(self, query: str, max_results: int = 5) -> List[Dict[str, Any]]:
        """Search specifically for news sources"""
        news_domains = [
            "reuters.com", "bbc.com", "cnn.com", "nytimes.com", 
            "washingtonpost.com", "techcrunch.com", "theverge.com",
            "bloomberg.com", "wsj.com", "forbes.com"
        ]
        
        return self.search(
            query=query + " news",
            max_results=max_results,
            include_domains=news_domains
        )
    
    def search_fact_check_sources(self, claim: str, max_results: int = 5) -> List[Dict[str, Any]]:
        """Search for fact-checking sources"""
        fact_check_domains = [
            "snopes.com", "factcheck.org", "politifact.com",
            "reuters.com", "bbc.com", "apnews.com"
        ]
        
        return self.search(
            query=claim + " fact check verification",
            max_results=max_results,
            include_domains=fact_check_domains
        )
