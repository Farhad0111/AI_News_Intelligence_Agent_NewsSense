"""
Simple models for NewsSense AI News Intelligence Agent
Using basic classes to avoid Pydantic compatibility issues
"""
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum
from dataclasses import dataclass

class AgentType(str, Enum):
    CONVERSATION = "conversation"
    TRENDING_NEWS = "trending_news"
    FACT_CHECKER = "fact_checker"
    NEWS_SUMMARIZER = "news_summarizer"

class UserIntent(str, Enum):
    GET_TRENDING = "get_trending"
    VERIFY_CLAIM = "verify_claim"
    SUMMARIZE_TOPIC = "summarize_topic"
    GENERAL_QUERY = "general_query"

@dataclass
class NewsArticle:
    title: str
    url: str
    source: str
    description: Optional[str] = None
    published_at: Optional[datetime] = None
    category: Optional[str] = None
    sentiment: Optional[str] = None

@dataclass
class TrendingNewsRequest:
    topic: str
    category: str = "general"
    max_results: int = 10

@dataclass
class TrendingNewsResponse:
    articles: List[NewsArticle]
    trending_topics: List[str]
    total_count: int
    generated_at: datetime = None
    
    def __post_init__(self):
        if self.generated_at is None:
            self.generated_at = datetime.now()

@dataclass
class FactCheckRequest:
    claim: str
    sources_limit: int = 5

@dataclass
class FactCheckSource:
    title: str
    url: str
    snippet: str
    credibility_score: Optional[float] = None

@dataclass
class FactCheckResponse:
    claim: str
    verdict: str
    confidence_score: float
    supporting_sources: List[FactCheckSource]
    contradicting_sources: List[FactCheckSource]
    summary: str
    checked_at: datetime = None
    
    def __post_init__(self):
        if self.checked_at is None:
            self.checked_at = datetime.now()

@dataclass
class SummarizeRequest:
    article_text: str
    max_length: int = 500
    summary_type: str = "bullet_points"

@dataclass
class SummarizeResponse:
    original_text: str
    summary: str
    key_points: List[str]
    word_count_original: int
    word_count_summary: int
    compression_ratio: float
    generated_at: datetime = None
    
    def __post_init__(self):
        if self.generated_at is None:
            self.generated_at = datetime.now()

@dataclass
class ConversationRequest:
    user_message: str
    session_id: Optional[str] = None

@dataclass
class ConversationResponse:
    response: str
    intent: UserIntent
    routed_to_agent: AgentType
    confidence_score: float
    session_id: str
    timestamp: datetime = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()

@dataclass
class AgentLog:
    agent_type: AgentType
    action: str
    input_data: Dict[str, Any]
    output_data: Dict[str, Any]
    execution_time: float
    success: bool
    error_message: Optional[str] = None
    timestamp: datetime = None
    session_id: Optional[str] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()

@dataclass
class SystemMetrics:
    total_requests: int = 0
    successful_requests: int = 0
    failed_requests: int = 0
    average_response_time: float = 0.0
    trending_news_requests: int = 0
    fact_check_requests: int = 0
    summarization_requests: int = 0
    last_updated: datetime = None
    
    def __post_init__(self):
        if self.last_updated is None:
            self.last_updated = datetime.now()

@dataclass
class ErrorResponse:
    error: str
    error_code: str
    timestamp: datetime = None
    details: Optional[Dict[str, Any]] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
