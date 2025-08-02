"""
Trending News Agent - Fetches and analyzes trending news
"""
import requests
from newsapi import NewsApiClient
from collections import Counter
from typing import List, Dict, Any
from datetime import datetime, timedelta
from simple_models import (
    TrendingNewsRequest, TrendingNewsResponse, NewsArticle, AgentType
)
from agents.base_agent import BaseAgent
from config import NEWS_API_KEY, NEWS_CATEGORIES, MAX_HEADLINES

class TrendingNewsAgent(BaseAgent):
    """Agent for fetching and analyzing trending news"""
    
    def __init__(self):
        super().__init__(AgentType.TRENDING_NEWS)
        self.newsapi = NewsApiClient(api_key=NEWS_API_KEY) if NEWS_API_KEY else None
        self.mock_data = self._create_mock_data()
    
    def _create_mock_data(self) -> List[Dict[str, Any]]:
        """Create mock news data for demonstration"""
        return [
            {
                "title": "Meta Announces Revolutionary AI Language Model",
                "description": "Meta unveils new LLM that surpasses GPT-4 in multiple benchmarks",
                "url": "https://example.com/meta-ai-news",
                "source": {"name": "TechCrunch"},
                "publishedAt": "2025-08-01T10:00:00Z",
                "category": "technology"
            },
            {
                "title": "Elon Musk's Grok AI Receives Major Update",
                "description": "xAI announces significant improvements to Grok's reasoning capabilities",
                "url": "https://example.com/grok-update",
                "source": {"name": "The Verge"},
                "publishedAt": "2025-08-01T09:30:00Z",
                "category": "technology"
            },
            {
                "title": "Apple and OpenAI Partnership Talks Continue",
                "description": "Sources suggest ongoing negotiations between Apple and OpenAI for AI integration",
                "url": "https://example.com/apple-openai",
                "source": {"name": "Reuters"},
                "publishedAt": "2025-08-01T08:15:00Z",
                "category": "technology"
            },
            {
                "title": "Climate Change Summit Reaches Historic Agreement",
                "description": "World leaders agree on ambitious carbon reduction targets",
                "url": "https://example.com/climate-summit",
                "source": {"name": "BBC News"},
                "publishedAt": "2025-08-01T07:45:00Z",
                "category": "general"
            },
            {
                "title": "Stock Markets Hit Record Highs Amid AI Boom",
                "description": "Technology stocks drive markets to new peaks as AI adoption accelerates",
                "url": "https://example.com/stock-markets",
                "source": {"name": "Financial Times"},
                "publishedAt": "2025-08-01T06:30:00Z",
                "category": "business"
            }
        ]
    
    def get_trending_news(self, topic: str, category: str = "general", max_results: int = MAX_HEADLINES) -> List[Dict[str, Any]]:
        """Fetch trending news from NewsAPI or mock data"""
        
        if self.newsapi and NEWS_API_KEY != "your_news_api_key_here":
            try:
                # Real NewsAPI call
                if category in NEWS_CATEGORIES:
                    headlines = self.newsapi.get_top_headlines(
                        category=category,
                        language='en',
                        page_size=max_results
                    )
                else:
                    headlines = self.newsapi.get_everything(
                        q=topic,
                        language='en',
                        sort_by='publishedAt',
                        page_size=max_results
                    )
                
                return headlines.get('articles', [])
            except Exception as e:
                print(f"NewsAPI error: {e}, falling back to mock data")
        
        # Filter mock data based on topic/category
        filtered_articles = []
        for article in self.mock_data:
            if (topic.lower() in article['title'].lower() or 
                topic.lower() in article.get('description', '').lower() or
                category == article.get('category', 'general')):
                filtered_articles.append(article)
        
        return filtered_articles[:max_results]
    
    def extract_trending_topics(self, articles: List[Dict[str, Any]]) -> List[str]:
        """Extract trending topics from articles using keyword frequency"""
        all_words = []
        
        for article in articles:
            title_words = article.get('title', '').lower().split()
            desc_words = article.get('description', '').lower().split()
            all_words.extend(title_words + desc_words)
        
        # Filter out common words and short words
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might', 'must', 'can', 'new', 'says', 'said'}
        
        filtered_words = [word.strip('.,!?";:()[]{}') for word in all_words 
                         if len(word) > 3 and word.lower() not in stop_words]
        
        # Count word frequency and return top topics
        word_counts = Counter(filtered_words)
        trending_topics = [word for word, count in word_counts.most_common(10) 
                          if count > 1]
        
        return trending_topics
    
    def convert_to_news_article(self, article_data: Dict[str, Any]) -> NewsArticle:
        """Convert API response to NewsArticle model"""
        return NewsArticle(
            title=article_data.get('title', ''),
            description=article_data.get('description'),
            url=article_data.get('url', ''),
            source=article_data.get('source', {}).get('name', 'Unknown'),
            published_at=self._parse_datetime(article_data.get('publishedAt')),
            category=article_data.get('category'),
            sentiment=self._analyze_sentiment(article_data.get('title', '') + ' ' + article_data.get('description', ''))
        )
    
    def _parse_datetime(self, date_string: str) -> datetime:
        """Parse datetime string"""
        if not date_string:
            return datetime.now()
        try:
            return datetime.fromisoformat(date_string.replace('Z', '+00:00'))
        except:
            return datetime.now()
    
    def _analyze_sentiment(self, text: str) -> str:
        """Simple sentiment analysis based on keywords"""
        positive_words = ['breakthrough', 'success', 'growth', 'positive', 'improve', 'advance', 'win', 'agree', 'boost']
        negative_words = ['crisis', 'decline', 'problem', 'issue', 'concern', 'threat', 'risk', 'failure', 'drop']
        
        text_lower = text.lower()
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)
        
        if positive_count > negative_count:
            return "positive"
        elif negative_count > positive_count:
            return "negative"
        else:
            return "neutral"
    
    def process(self, request: TrendingNewsRequest) -> TrendingNewsResponse:
        """Process trending news request"""
        
        def _process():
            # Fetch news articles
            articles_data = self.get_trending_news(
                topic=request.topic,
                category=request.category,
                max_results=request.max_results
            )
            
            # Convert to NewsArticle models
            articles = [self.convert_to_news_article(article) for article in articles_data]
            
            # Extract trending topics
            trending_topics = self.extract_trending_topics(articles_data)
            
            return TrendingNewsResponse(
                articles=articles,
                trending_topics=trending_topics,
                total_count=len(articles)
            )
        
        return self.execute_with_logging(
            action="get_trending_news",
            input_data={
                "topic": request.topic,
                "category": request.category,
                "max_results": request.max_results
            },
            func=_process
        )
