# 🧠 NewsSense - AI News Intelligence Agent

[![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-blue?logo=github)](https://github.com/Farhad0111/AI_News_Intelligence_Agent_NewsSense)
[![Python](https://img.shields.io/badge/Python-3.8+-green?logo=python)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28.0-FF4B4B?logo=streamlit)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A sophisticated multi-agent system built with Python and Streamlit that helps users track, verify, and summarize breaking news from across the web.

## 🌟 Features

### 🤖 Multi-Agent Architecture
- **Conversation Agent**: Entry point and intelligent router for user queries
- **Trending News Agent**: Fetches and analyzes trending headlines across categories  
- **Fact Checker Agent**: Verifies claims using RAG and web search
- **News Summarizer Agent**: Generates concise summaries of news articles

### 📊 Key Capabilities
- **Intent Detection**: Automatically routes queries to the right specialist agent
- **Real-time News**: Fetches trending headlines using NewsAPI
- **Fact Verification**: Uses web search and RAG to verify claims with confidence scores
- **Smart Summarization**: Creates bullet-point or paragraph summaries with key points extraction
- **Performance Logging**: Comprehensive logging with Logfire and Pydantic validation
- **Interactive UI**: Clean, responsive Streamlit interface

## 🛠 Technology Stack

- **Frontend**: Streamlit
- **Backend**: Python 3.8+
- **AI/ML**: OpenAI GPT-4, Sentence Transformers
- **Data Storage**: ChromaDB (Vector Database)
- **APIs**: NewsAPI, Tavily (Web Search), OpenAI
- **Logging**: Logfire with Pydantic models
- **Validation**: Pydantic for data models and validation

## 📋 Prerequisites

- Python 3.8 or higher
- OpenAI API key
- NewsAPI key (included in .env)
- Tavily API key (included in .env)
- Logfire token (included in .env)

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/Farhad0111/AI_News_Intelligence_Agent_NewsSense.git
cd AI_News_Intelligence_Agent_NewsSense
```

### 2. Set Up Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv newssense_env

# Activate virtual environment
# Windows:
newssense_env\Scripts\activate
# macOS/Linux:
source newssense_env/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Copy the `.env` file and add your OpenAI API key:
```bash
# Add your OpenAI API key to .env file
OPENAI_API_KEY=your_openai_api_key_here
```

The other API keys are already configured for demo purposes.

### 5. Run the Application
```bash
streamlit run app.py
```

### 6. Open in Browser
Navigate to `http://localhost:8501` in your web browser.

## 📸 Screenshots

### Main Dashboard
![NewsSense Dashboard](https://via.placeholder.com/800x400/1f1f1f/ffffff?text=NewsSense+Dashboard)

### Fact Checker Interface
![Fact Checker](https://via.placeholder.com/800x400/1f1f1f/ffffff?text=Fact+Checker+Interface)

### News Summarizer
![News Summarizer](https://via.placeholder.com/800x400/1f1f1f/ffffff?text=News+Summarizer)

*Note: Replace placeholder images with actual screenshots of your application*

## 📖 Usage Guide

### 💬 Chat Interface
Start with general queries and let the conversation agent route you:
- "What's trending in AI today?"
- "Is it true that Apple acquired OpenAI?"
- "Summarize this article for me"

### 📈 Trending News
- Select topics and categories
- View trending keywords
- Browse latest articles with sentiment analysis
- Filter by news category (tech, business, science, etc.)

### ✅ Fact Checker
- Enter any claim to verify
- Get confidence scores and verdicts
- View supporting and contradicting sources
- See credibility ratings for sources

### ✍️ News Summarizer
- Paste article text
- Choose summary type (bullet points or paragraph)
- Set maximum summary length
- Extract key points automatically

## 🏗 Architecture

### System Flow
```
User Input
    ↓
🧠 Conversation Agent (Router)
    ├── 📈 Trending News Agent → NewsAPI
    ├── ✅ Fact Checker Agent → Tavily API + RAG
    └── ✍️ News Summarizer Agent → OpenAI
    
All interactions logged → Logfire
```

### Data Models (Pydantic)
- `ConversationRequest/Response`
- `TrendingNewsRequest/Response`
- `FactCheckRequest/Response`
- `SummarizeRequest/Response`
- `AgentLog` for comprehensive logging

### Agent Communication
Each agent inherits from `BaseAgent` and implements:
- Automatic logging with Logfire
- Pydantic validation
- Error handling and fallbacks
- Performance tracking

## 🔧 Configuration

### Environment Variables (.env)
```bash
# API Keys
newsAPI=5a5bbe17dbcc45b5b5d058de74c29ec0
logfire_token=pylf_v1_eu_P3HtzGXBYsprvYJ86nWfkdzw5MnR25ZmKty8B2zwdkxN
GitHub_Api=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
Tavily_API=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
model=gpt-4
OPENAI_API_KEY=your_openai_api_key_here
```

### Configuration (config.py)
- API endpoints and keys
- Application settings
- News categories
- Agent parameters
- Logging configuration

## 📁 Project Structure

```
newssense/
├── app.py                 # Main Streamlit application
├── config.py             # Configuration settings
├── models.py             # Pydantic data models
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables
├── agents/              # Agent implementations
│   ├── __init__.py
│   ├── base_agent.py    # Base agent class
│   ├── conversation_agent.py
│   ├── trending_news_agent.py
│   ├── fact_checker_agent.py
│   └── news_summarizer_agent.py
├── utils/               # Utility modules
│   ├── __init__.py
│   ├── web_search.py    # Web search tool
│   ├── rag_tool.py      # RAG implementation
│   └── logging_utils.py # Logging utilities
└── README.md           # This file
```

## 🧪 Example Interactions

### Trending News Query
```
User: "What's happening in tech today?"
System: Routes to Trending News Agent
Output: Latest tech headlines with trending topics
```

### Fact Check Query
```
User: "Did Apple acquire OpenAI?"
System: Routes to Fact Checker Agent
Output: Verdict: False, Confidence: 85%, Sources provided
```

### Summarization Query
```
User: "Summarize this article: [long article text]"
System: Routes to News Summarizer Agent
Output: Bullet points + key insights + compression stats
```

## 🔍 Monitoring & Logging

### Logfire Integration
- Real-time agent performance tracking
- User interaction logging
- Error monitoring and alerting
- System metrics dashboard

### Performance Metrics
- Request/response times
- Success/failure rates
- Agent usage statistics
- User interaction patterns

## 🛡 Error Handling

- Graceful fallbacks for API failures
- Mock data for offline development
- Comprehensive error logging
- User-friendly error messages

## 🔮 Future Enhancements

- [ ] Real-time news streaming
- [ ] Multi-language support
- [ ] Custom news source integration
- [ ] Advanced sentiment analysis
- [ ] User preference learning
- [ ] Export functionality
- [ ] API endpoints for integration
- [ ] Mobile-responsive design

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For issues and questions:
1. Check the troubleshooting section below
2. Open an issue on GitHub
3. Contact the development team

## 🔧 Troubleshooting

### Common Issues

**1. Import Errors**
```bash
# Solution: Install all dependencies
pip install -r requirements.txt
```

**2. API Key Errors**
```bash
# Solution: Check .env file configuration
# Make sure OPENAI_API_KEY is set
```

**3. ChromaDB Errors**
```bash
# Solution: Clear vector database
rm -rf ./data/vector_db
# Restart the application
```

**4. Streamlit Port Issues**
```bash
# Solution: Use different port
streamlit run app.py --server.port 8502
```

### Demo Mode
If API keys are not configured, the system automatically falls back to mock data for demonstration purposes.

## 📈 Performance Tips

1. **Vector Database**: The RAG tool creates a local ChromaDB instance for fast retrieval
2. **Caching**: Streamlit caching is used for agent initialization
3. **Fallbacks**: Mock data ensures functionality even without API access
4. **Async Processing**: Consider implementing async operations for better performance

---

**Built with ❤️ using Python, Streamlit, and cutting-edge AI technologies**
