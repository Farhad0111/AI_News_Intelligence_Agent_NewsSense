"""
Pydantic models for NewsSense AI News Intelligence Agent
"""
from pydantic import BaseModel, Field, validator
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum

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

class NewsArticle(BaseModel):
    title: str = Field(..., description="Article title")
    description: Optional[str] = Field(None, description="Article description")
    url: str = Field(..., description="Article URL")
    source: str = Field(..., description="News source")
    published_at: Optional[datetime] = Field(None, description="Publication date")
    category: Optional[str] = Field(None, description="News category")
    sentiment: Optional[str] = Field(None, description="Article sentiment")

class TrendingNewsRequest(BaseModel):
    topic: str = Field(..., description="Topic to get trending news for")
    category: Optional[str] = Field("general", description="News category")
    max_results: Optional[int] = Field(10, description="Maximum number of results")

class TrendingNewsResponse(BaseModel):
    articles: List[NewsArticle] = Field(..., description="List of trending articles")
    trending_topics: List[str] = Field(..., description="List of trending topics")
    total_count: int = Field(..., description="Total number of articles found")
    generated_at: datetime = Field(default_factory=datetime.now)

class FactCheckRequest(BaseModel):
    claim: str = Field(..., description="Claim to fact-check")
    sources_limit: Optional[int] = Field(5, description="Maximum number of sources to check")

class FactCheckSource(BaseModel):
    title: str = Field(..., description="Source title")
    url: str = Field(..., description="Source URL")
    snippet: str = Field(..., description="Relevant snippet from source")
    credibility_score: Optional[float] = Field(None, description="Source credibility score")

class FactCheckResponse(BaseModel):
    claim: str = Field(..., description="Original claim")
    verdict: str = Field(..., description="Fact-check verdict (True/False/Partially True/Unverified)")
    confidence_score: float = Field(..., description="Confidence score (0-1)")
    supporting_sources: List[FactCheckSource] = Field(..., description="Supporting sources")
    contradicting_sources: List[FactCheckSource] = Field(..., description="Contradicting sources")
    summary: str = Field(..., description="Summary of fact-check results")
    checked_at: datetime = Field(default_factory=datetime.now)

class SummarizeRequest(BaseModel):
    article_text: str = Field(..., description="Article text to summarize")
    max_length: Optional[int] = Field(500, description="Maximum summary length")
    summary_type: Optional[str] = Field("bullet_points", description="Summary type: bullet_points or paragraph")

class SummarizeResponse(BaseModel):
    original_text: str = Field(..., description="Original article text")
    summary: str = Field(..., description="Generated summary")
    key_points: List[str] = Field(..., description="Key points extracted")
    word_count_original: int = Field(..., description="Original text word count")
    word_count_summary: int = Field(..., description="Summary word count")
    compression_ratio: float = Field(..., description="Compression ratio")
    generated_at: datetime = Field(default_factory=datetime.now)

class ConversationRequest(BaseModel):
    user_message: str = Field(..., description="User's message")
    session_id: Optional[str] = Field(None, description="Session ID for tracking")

class ConversationResponse(BaseModel):
    response: str = Field(..., description="Agent response")
    intent: UserIntent = Field(..., description="Detected user intent")
    routed_to_agent: AgentType = Field(..., description="Agent that handled the request")
    confidence_score: float = Field(..., description="Intent detection confidence")
    session_id: str = Field(..., description="Session ID")
    timestamp: datetime = Field(default_factory=datetime.now)

class AgentLog(BaseModel):
    agent_type: AgentType = Field(..., description="Type of agent")
    action: str = Field(..., description="Action performed")
    input_data: Dict[str, Any] = Field(..., description="Input data")
    output_data: Dict[str, Any] = Field(..., description="Output data")
    execution_time: float = Field(..., description="Execution time in seconds")
    success: bool = Field(..., description="Whether the action was successful")
    error_message: Optional[str] = Field(None, description="Error message if any")
    timestamp: datetime = Field(default_factory=datetime.now)
    session_id: Optional[str] = Field(None, description="Session ID")

class SystemMetrics(BaseModel):
    total_requests: int = Field(default=0)
    successful_requests: int = Field(default=0)
    failed_requests: int = Field(default=0)
    average_response_time: float = Field(default=0.0)
    trending_news_requests: int = Field(default=0)
    fact_check_requests: int = Field(default=0)
    summarization_requests: int = Field(default=0)
    last_updated: datetime = Field(default_factory=datetime.now)

class ErrorResponse(BaseModel):
    error: str = Field(..., description="Error message")
    error_code: str = Field(..., description="Error code")
    timestamp: datetime = Field(default_factory=datetime.now)
    details: Optional[Dict[str, Any]] = Field(None, description="Additional error details")

# Validators
@validator('confidence_score', 'compression_ratio', allow_reuse=True)
def validate_score_range(cls, v):
    if v is not None and not 0 <= v <= 1:
        raise ValueError('Score must be between 0 and 1')
    return v