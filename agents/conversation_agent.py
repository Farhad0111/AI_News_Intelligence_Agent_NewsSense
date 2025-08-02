"""
Conversation Agent - Entry point and router for user queries
"""
import re
import uuid
from typing import Dict, Any
from simple_models import (
    ConversationRequest, ConversationResponse, UserIntent, AgentType
)
from agents.base_agent import BaseAgent

class ConversationAgent(BaseAgent):
    """Conversation Agent that routes user queries to appropriate specialist agents"""
    
    def __init__(self):
        super().__init__(AgentType.CONVERSATION)
        self.intent_patterns = {
            UserIntent.GET_TRENDING: [
                r"trending|latest|recent|current|today|now|happening",
                r"news|headlines|stories|articles",
                r"what.*happening|what.*new|show.*news"
            ],
            UserIntent.VERIFY_CLAIM: [
                r"verify|fact.?check|true|false|confirm|validate",
                r"is.*true|did.*happen|confirm.*that",
                r"check.*claim|verify.*statement"
            ],
            UserIntent.SUMMARIZE_TOPIC: [
                r"summarize|summary|brief|digest|key.*points",
                r"tldr|give.*overview|main.*points",
                r"condense|shorten|extract.*key"
            ]
        }
    
    def detect_intent(self, user_message: str) -> tuple[UserIntent, float]:
        """Detect user intent from message"""
        user_message_lower = user_message.lower()
        intent_scores = {}
        
        for intent, patterns in self.intent_patterns.items():
            score = 0
            for pattern in patterns:
                if re.search(pattern, user_message_lower):
                    score += 1
            
            if score > 0:
                intent_scores[intent] = score / len(patterns)
        
        if not intent_scores:
            return UserIntent.GENERAL_QUERY, 0.5
        
        best_intent = max(intent_scores, key=intent_scores.get)
        confidence = intent_scores[best_intent]
        
        return best_intent, confidence
    
    def route_to_agent(self, intent: UserIntent) -> AgentType:
        """Route intent to appropriate agent"""
        routing_map = {
            UserIntent.GET_TRENDING: AgentType.TRENDING_NEWS,
            UserIntent.VERIFY_CLAIM: AgentType.FACT_CHECKER,
            UserIntent.SUMMARIZE_TOPIC: AgentType.NEWS_SUMMARIZER,
            UserIntent.GENERAL_QUERY: AgentType.CONVERSATION
        }
        return routing_map.get(intent, AgentType.CONVERSATION)
    
    def generate_general_response(self, user_message: str) -> str:
        """Generate a general response for queries that don't match specific intents"""
        responses = {
            "greeting": "Hello! I'm NewsSense, your AI news intelligence agent. How can I help you today?",
            "trending": "I can help you get trending news! Try asking: 'What's trending in technology today?' or 'Show me latest business news'",
            "fact_check": "I can fact-check claims for you! Try asking: 'Is it true that...?' or 'Verify this claim: [your claim]'",
            "summarize": "I can summarize news articles! Try asking: 'Summarize this article: [paste article text]' or use the summarizer tool.",
            "help": "I can help you with:\n• 📈 Trending News - Get latest headlines\n• ✅ Fact Checking - Verify claims\n• ✍️ News Summarization - Summarize articles\n• 💬 General conversation about news"
        }
        
        user_lower = user_message.lower()
        
        if any(word in user_lower for word in ["hello", "hi", "hey", "greetings"]):
            return responses["greeting"]
        elif any(word in user_lower for word in ["help", "what can you do", "capabilities"]):
            return responses["help"]
        elif "trending" in user_lower:
            return responses["trending"]
        elif any(word in user_lower for word in ["fact", "check", "verify"]):
            return responses["fact_check"]
        elif "summarize" in user_lower:
            return responses["summarize"]
        else:
            return "I'm here to help with news intelligence! You can ask me about trending news, fact-checking claims, or summarizing articles. What would you like to know?"
    
    def process(self, request: ConversationRequest) -> ConversationResponse:
        """Process conversation request and route to appropriate agent"""
        
        def _process():
            # Generate session ID if not provided
            session_id = request.session_id or str(uuid.uuid4())
            
            # Detect intent
            intent, confidence = self.detect_intent(request.user_message)
            
            # Route to appropriate agent
            target_agent = self.route_to_agent(intent)
            
            # Generate response based on routing
            if target_agent == AgentType.CONVERSATION:
                response_text = self.generate_general_response(request.user_message)
            else:
                # For now, provide guidance on how to use other agents
                agent_guidance = {
                    AgentType.TRENDING_NEWS: "I can help you get trending news! Try asking: 'What's trending in technology today?' or 'Show me latest business news'",
                    AgentType.FACT_CHECKER: "I can fact-check claims for you! Try asking: 'Is it true that...?' or 'Verify this claim: [your claim]'",
                    AgentType.NEWS_SUMMARIZER: "I can summarize news articles! Try asking: 'Summarize this article: [paste article text]' or use the summarizer tool."
                }
                response_text = agent_guidance.get(target_agent, "How can I help you with news intelligence today?")
            
            return ConversationResponse(
                response=response_text,
                intent=intent,
                routed_to_agent=target_agent,
                confidence_score=confidence,
                session_id=session_id
            )
        
        return self.execute_with_logging(
            action="process_conversation",
            input_data={"user_message": request.user_message},
            func=_process,
            session_id=request.session_id
        )
    
    def get_available_commands(self) -> Dict[str, str]:
        """Get available commands and their descriptions"""
        return {
            "trending": "Get trending news on a specific topic",
            "verify": "Fact-check a claim or statement", 
            "summarize": "Summarize a news article or topic",
            "help": "Show available commands"
        }
