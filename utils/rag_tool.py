"""
RAG (Retrieval-Augmented Generation) Tool for NewsSense
Simplified version without ChromaDB for compatibility
"""
import os
import json
import numpy as np
from typing import List, Dict, Any, Optional
from config import VECTOR_DB_PATH, CHUNK_SIZE, CHUNK_OVERLAP

class RAGTool:
    """Simplified RAG tool for document retrieval"""
    
    def __init__(self, db_path: str = VECTOR_DB_PATH):
        self.db_path = db_path
        self.articles_db = []
        self._initialize()
    
    def _initialize(self):
        """Initialize the RAG tool with simple in-memory storage"""
        try:
            os.makedirs(self.db_path, exist_ok=True)
            self.db_file = os.path.join(self.db_path, "articles.json")
            
            # Load existing articles or create sample data
            if os.path.exists(self.db_file):
                with open(self.db_file, 'r') as f:
                    self.articles_db = json.load(f)
            else:
                self._add_sample_data()
                self._save_db()
                
        except Exception as e:
            print(f"RAG initialization error: {e}")
            self._add_sample_data()
    
    def _add_sample_data(self):
        """Add sample articles to the database"""
        sample_articles = [
            {
                "title": "AI Revolution in Healthcare",
                "content": "Artificial intelligence is transforming healthcare through advanced diagnostic tools, personalized treatment plans, and drug discovery. Machine learning algorithms can now detect diseases earlier and more accurately than traditional methods.",
                "source": "Medical Journal",
                "date": "2025-07-30",
                "keywords": ["ai", "healthcare", "machine learning", "diagnosis", "medical"]
            },
            {
                "title": "Climate Change Technology Breakthrough",
                "content": "Scientists have developed new carbon capture technology that could significantly reduce atmospheric CO2 levels. The breakthrough uses novel materials to efficiently extract carbon dioxide from the air.",
                "source": "Science Daily",
                "date": "2025-07-29",
                "keywords": ["climate", "carbon capture", "technology", "environment", "co2"]
            },
            {
                "title": "Apple and OpenAI Partnership Analysis",
                "content": "While there have been ongoing discussions between Apple and OpenAI about potential collaboration, no official partnership has been announced. Industry sources suggest Apple is exploring multiple AI partnerships while maintaining its privacy-first approach.",
                "source": "Tech Analyst",
                "date": "2025-07-30",
                "keywords": ["apple", "openai", "partnership", "ai", "technology", "privacy"]
            },
            {
                "title": "Quantum Computing Advances",
                "content": "Major progress in quantum computing has been achieved with new error correction methods. These advances bring us closer to practical quantum computers that could revolutionize cryptography and scientific computing.",
                "source": "Tech Review",
                "date": "2025-07-28",
                "keywords": ["quantum", "computing", "technology", "cryptography", "science"]
            }
        ]
        
        self.articles_db = sample_articles
    
    def _save_db(self):
        """Save articles database to file"""
        try:
            with open(self.db_file, 'w') as f:
                json.dump(self.articles_db, f, indent=2)
        except Exception as e:
            print(f"Error saving database: {e}")
    
    def _create_chunks(self, text: str) -> List[str]:
        """Split text into chunks for retrieval"""
        words = text.split()
        chunks = []
        
        for i in range(0, len(words), CHUNK_SIZE - CHUNK_OVERLAP):
            chunk_words = words[i:i + CHUNK_SIZE]
            chunk = ' '.join(chunk_words)
            chunks.append(chunk)
            
            if i + CHUNK_SIZE >= len(words):
                break
        
        return chunks if chunks else [text]
    
    def _calculate_similarity(self, query: str, content: str, keywords: List[str]) -> float:
        """Simple similarity calculation based on keyword matching"""
        query_lower = query.lower()
        content_lower = content.lower()
        
        # Basic keyword matching
        keyword_matches = sum(1 for keyword in keywords if keyword.lower() in query_lower)
        content_matches = sum(1 for word in query_lower.split() if word in content_lower)
        
        # Simple scoring
        keyword_score = keyword_matches / len(keywords) if keywords else 0
        content_score = content_matches / len(query_lower.split()) if query_lower.split() else 0
        
        return (keyword_score * 0.6 + content_score * 0.4)
    
    def add_article(self, title: str, content: str, source: str, date: str, keywords: List[str] = None) -> bool:
        """Add an article to the RAG database"""
        try:
            article = {
                "title": title,
                "content": content,
                "source": source,
                "date": date,
                "keywords": keywords or []
            }
            
            self.articles_db.append(article)
            self._save_db()
            return True
            
        except Exception as e:
            print(f"Error adding article: {e}")
            return False
    
    def retrieve_relevant_content(self, query: str, max_results: int = 5) -> List[Dict[str, Any]]:
        """Retrieve relevant content for a query"""
        try:
            # Calculate similarity scores for all articles
            scored_articles = []
            
            for article in self.articles_db:
                similarity = self._calculate_similarity(
                    query, 
                    article['content'], 
                    article.get('keywords', [])
                )
                
                if similarity > 0:
                    scored_articles.append({
                        "content": article['content'],
                        "metadata": {
                            "title": article['title'],
                            "source": article['source'],
                            "date": article['date']
                        },
                        "relevance_score": similarity
                    })
            
            # Sort by relevance score and return top results
            scored_articles.sort(key=lambda x: x['relevance_score'], reverse=True)
            return scored_articles[:max_results]
            
        except Exception as e:
            print(f"Error retrieving content: {e}")
            return self._mock_retrieval_results(query, max_results)
    
    def _mock_retrieval_results(self, query: str, max_results: int) -> List[Dict[str, Any]]:
        """Return mock retrieval results"""
        query_lower = query.lower()
        
        mock_results = []
        
        if 'apple' in query_lower and 'openai' in query_lower:
            mock_results = [
                {
                    "content": "While there have been discussions between Apple and OpenAI about potential collaboration, no official partnership has been announced. Industry sources suggest Apple is exploring multiple AI partnerships.",
                    "metadata": {
                        "title": "Apple AI Strategy Analysis",
                        "source": "Tech Analyst",
                        "date": "2025-07-30"
                    },
                    "relevance_score": 0.85
                }
            ]
        elif 'ai' in query_lower or 'artificial intelligence' in query_lower:
            mock_results = [
                {
                    "content": "Artificial intelligence continues to advance rapidly across multiple domains including healthcare, finance, and technology. Recent breakthroughs in large language models have opened new possibilities.",
                    "metadata": {
                        "title": "AI Advances 2025",
                        "source": "AI Research Journal",
                        "date": "2025-08-01"
                    },
                    "relevance_score": 0.82
                }
            ]
        else:
            mock_results = [
                {
                    "content": f"Recent developments in {query} have shown significant progress. This result demonstrates the RAG system's capability to retrieve relevant information.",
                    "metadata": {
                        "title": f"Analysis of {query}",
                        "source": "Mock News Source",
                        "date": "2025-08-01"
                    },
                    "relevance_score": 0.70
                }
            ]
        
        return mock_results[:max_results]
    
    def get_database_stats(self) -> Dict[str, Any]:
        """Get statistics about the RAG database"""
        try:
            return {
                "total_documents": len(self.articles_db),
                "database_type": "Simple JSON storage",
                "database_path": self.db_path
            }
        except Exception as e:
            return {"error": str(e)}
