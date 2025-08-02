"""
News Summarizer Agent - Summarizes news articles and content
"""
import re
from typing import List
from simple_models import (
    SummarizeRequest, SummarizeResponse, AgentType
)
from agents.base_agent import BaseAgent
from config import SUMMARY_MAX_LENGTH

class NewsSummarizerAgent(BaseAgent):
    """Agent for summarizing news articles and content"""
    
    def __init__(self):
        super().__init__(AgentType.NEWS_SUMMARIZER)
    
    def count_words(self, text: str) -> int:
        """Count words in text"""
        return len(text.split())
    
    def extract_key_points(self, text: str, max_points: int = 5) -> List[str]:
        """Extract key points from text using simple heuristics"""
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if len(s.strip()) > 20]
        
        # Score sentences based on length and keywords
        important_keywords = [
            'announce', 'reveal', 'discover', 'breakthrough', 'major', 'significant',
            'important', 'key', 'critical', 'essential', 'research', 'study',
            'report', 'according', 'expert', 'official', 'confirm'
        ]
        
        scored_sentences = []
        for sentence in sentences:
            score = 0
            sentence_lower = sentence.lower()
            
            # Score based on keyword presence
            for keyword in important_keywords:
                if keyword in sentence_lower:
                    score += 1
            
            # Prefer sentences of medium length
            word_count = len(sentence.split())
            if 10 <= word_count <= 30:
                score += 1
            
            if score > 0:
                scored_sentences.append((sentence, score))
        
        # Sort by score and return top points
        scored_sentences.sort(key=lambda x: x[1], reverse=True)
        key_points = [sentence for sentence, _ in scored_sentences[:max_points]]
        
        return key_points
    
    def generate_summary(self, text: str, max_length: int, summary_type: str) -> str:
        """Generate summary using extractive summarization"""
        
        # Use extractive summarization directly
        summary = self.extractive_summary(text, max_length)
        
        if summary_type == "bullet_points":
            # Convert paragraph summary to bullet points
            sentences = re.split(r'[.!?]+', summary)
            sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
            
            if len(sentences) <= 3:
                return "\n".join([f"• {s}." for s in sentences])
            else:
                # Split into 3-5 bullet points
                bullets = []
                words_per_bullet = max_length // min(5, len(sentences))
                current_bullet = ""
                current_words = 0
                
                for sentence in sentences:
                    sentence_words = len(sentence.split())
                    if current_words + sentence_words <= words_per_bullet or not current_bullet:
                        current_bullet += sentence + ". "
                        current_words += sentence_words
                    else:
                        bullets.append(f"• {current_bullet.strip()}")
                        current_bullet = sentence + ". "
                        current_words = sentence_words
                        
                        if len(bullets) >= 4:  # Limit to 5 bullets max
                            break
                
                if current_bullet and len(bullets) < 5:
                    bullets.append(f"• {current_bullet.strip()}")
                
                return "\n".join(bullets)
        
        return summary
    
    def extractive_summary(self, text: str, max_length: int) -> str:
        """Create extractive summary by selecting important sentences"""
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
        
        if not sentences:
            return "Unable to generate summary."
        
        # Take first few sentences up to max_length
        summary_parts = []
        word_count = 0
        
        for sentence in sentences:
            sentence_words = len(sentence.split())
            if word_count + sentence_words <= max_length:
                summary_parts.append(sentence)
                word_count += sentence_words
            else:
                break
        
        if not summary_parts:
            # If first sentence is too long, truncate it
            first_sentence = sentences[0]
            words = first_sentence.split()[:max_length]
            return ' '.join(words) + "..."
        
        return '. '.join(summary_parts) + '.'
    
    def clean_text(self, text: str) -> str:
        """Clean and normalize text"""
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove URLs
        text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)
        
        # Remove email addresses
        text = re.sub(r'\S+@\S+', '', text)
        
        # Remove excessive punctuation
        text = re.sub(r'[.]{3,}', '...', text)
        
        return text.strip()
    
    def process(self, request: SummarizeRequest) -> SummarizeResponse:
        """Process summarization request"""
        
        def _process():
            # Clean the input text
            cleaned_text = self.clean_text(request.article_text)
            
            # Count original words
            original_word_count = self.count_words(cleaned_text)
            
            # Generate summary
            summary = self.generate_summary(
                cleaned_text, 
                request.max_length, 
                request.summary_type
            )
            
            # Extract key points
            key_points = self.extract_key_points(cleaned_text)
            
            # Count summary words
            summary_word_count = self.count_words(summary)
            
            # Calculate compression ratio
            compression_ratio = summary_word_count / original_word_count if original_word_count > 0 else 0
            
            return SummarizeResponse(
                original_text=request.article_text,
                summary=summary,
                key_points=key_points,
                word_count_original=original_word_count,
                word_count_summary=summary_word_count,
                compression_ratio=compression_ratio
            )
        
        return self.execute_with_logging(
            action="summarize_news",
            input_data={
                "article_length": len(request.article_text),
                "max_length": request.max_length,
                "summary_type": request.summary_type
            },
            func=_process
        )
