"""
NewsSense - AI News Intelligence Agent
Streamlit Application
"""
import streamlit as st
import uuid
from datetime import datetime
from typing import Optional

# Configure page
st.set_page_config(
    page_title="NewsSense - AI News Intelligence",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import models and agents
from simple_models import (
    ConversationRequest, TrendingNewsRequest, FactCheckRequest, 
    SummarizeRequest, UserIntent, AgentType
)
from agents import (
    ConversationAgent, TrendingNewsAgent, FactCheckerAgent, NewsSummarizerAgent
)
from config import NEWS_CATEGORIES

# Initialize session state
if 'session_id' not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
if 'conversation_history' not in st.session_state:
    st.session_state.conversation_history = []
if 'agents_initialized' not in st.session_state:
    st.session_state.agents_initialized = False

@st.cache_resource
def initialize_agents():
    """Initialize all agents (cached for performance)"""
    return {
        'conversation': ConversationAgent(),
        'trending_news': TrendingNewsAgent(),
        'fact_checker': FactCheckerAgent(),
        'news_summarizer': NewsSummarizerAgent()
    }

# Initialize agents
if not st.session_state.agents_initialized:
    try:
        st.session_state.agents = initialize_agents()
        st.session_state.agents_initialized = True
    except Exception as e:
        st.error(f"Error initializing agents: {e}")
        st.stop()

def display_header():
    """Display application header"""
    st.title("🧠 NewsSense - AI News Intelligence Agent")
    st.markdown("""
    **Multi-agent system for tracking, verifying, and summarizing breaking news**
    
    Navigate through the sidebar to access different intelligence features:
    - 💬 **Chat**: General conversation and routing
    - 📈 **Trending News**: Get latest headlines and trending topics
    - ✅ **Fact Checker**: Verify claims and statements
    - ✍️ **News Summarizer**: Summarize articles and content
    """)

def display_sidebar():
    """Display sidebar with navigation and metrics"""
    st.sidebar.title("🔧 NewsSense Control Panel")
    
    # Navigation
    page = st.sidebar.selectbox(
        "Select Feature",
        ["💬 Chat", "📈 Trending News", "✅ Fact Checker", "✍️ News Summarizer"],
        key="navigation"
    )
    
    st.sidebar.markdown("---")
    
    # Session info
    st.sidebar.subheader("📊 Session Info")
    st.sidebar.text(f"Session ID: {st.session_state.session_id[:8]}...")
    st.sidebar.text(f"Conversations: {len(st.session_state.conversation_history)}")
    
    # Quick actions
    st.sidebar.subheader("⚡ Quick Actions")
    if st.sidebar.button("🔄 New Session"):
        st.session_state.session_id = str(uuid.uuid4())
        st.session_state.conversation_history = []
        st.rerun()
    
    if st.sidebar.button("🗑️ Clear History"):
        st.session_state.conversation_history = []
        st.rerun()
    
    return page

def chat_interface():
    """Chat interface for general conversation"""
    st.subheader("💬 General Chat")
    st.markdown("Ask me anything about news, and I'll route you to the right specialist!")
    
    # Chat input
    user_message = st.text_input(
        "Your message:",
        placeholder="What's happening in tech today? / Is it true that...? / Summarize this article...",
        key="chat_input"
    )
    
    if st.button("Send", type="primary") and user_message:
        try:
            # Create request
            request = ConversationRequest(
                user_message=user_message,
                session_id=st.session_state.session_id
            )
            
            # Process with conversation agent
            with st.spinner("Processing your message..."):
                response = st.session_state.agents['conversation'].process(request)
            
            # Store in history
            st.session_state.conversation_history.append({
                "timestamp": datetime.now(),
                "user_message": user_message,
                "response": response.response,
                "intent": response.intent.value,
                "routed_to": response.routed_to_agent.value,
                "confidence": response.confidence_score
            })
            
            # Display response
            st.success("Response:")
            st.write(response.response)
            
            # Show routing info
            st.info(f"🎯 Intent: {response.intent.value} | Agent: {response.routed_to_agent.value} | Confidence: {response.confidence_score:.2f}")
            
        except Exception as e:
            st.error(f"Error processing message: {e}")
    
    # Display conversation history
    if st.session_state.conversation_history:
        st.subheader("📜 Conversation History")
        for i, conv in enumerate(reversed(st.session_state.conversation_history[-5:])):
            with st.expander(f"Conversation {len(st.session_state.conversation_history) - i}"):
                st.write(f"**You:** {conv['user_message']}")
                st.write(f"**NewsSense:** {conv['response']}")
                st.caption(f"Intent: {conv['intent']} | Agent: {conv['routed_to']} | Time: {conv['timestamp'].strftime('%H:%M:%S')}")

def trending_news_interface():
    """Trending news interface"""
    st.subheader("📈 Trending News")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        topic = st.text_input(
            "Topic or Keywords:",
            placeholder="AI, technology, politics, etc.",
            value="technology"
        )
    
    with col2:
        category = st.selectbox(
            "Category:",
            ["general"] + NEWS_CATEGORIES,
            index=NEWS_CATEGORIES.index("technology") + 1 if "technology" in NEWS_CATEGORIES else 0
        )
    
    max_results = st.slider("Max Results:", min_value=5, max_value=20, value=10)
    
    if st.button("🔍 Get Trending News", type="primary"):
        try:
            request = TrendingNewsRequest(
                topic=topic,
                category=category,
                max_results=max_results
            )
            
            with st.spinner("Fetching trending news..."):
                response = st.session_state.agents['trending_news'].process(request)
            
            # Display results
            st.success(f"Found {response.total_count} articles")
            
            # Trending topics
            if response.trending_topics:
                st.subheader("🔥 Trending Topics")
                topics_text = " • ".join(response.trending_topics[:10])
                st.markdown(f"**{topics_text}**")
            
            # Articles
            st.subheader("📰 Latest Articles")
            for i, article in enumerate(response.articles):
                with st.expander(f"{i+1}. {article.title}"):
                    col1, col2 = st.columns([3, 1])
                    with col1:
                        if article.description:
                            st.write(article.description)
                        st.markdown(f"**Source:** {article.source}")
                        if article.published_at:
                            st.caption(f"Published: {article.published_at.strftime('%Y-%m-%d %H:%M')}")
                    with col2:
                        if article.sentiment:
                            sentiment_emoji = {"positive": "😊", "negative": "😔", "neutral": "😐"}
                            st.metric("Sentiment", article.sentiment, delta=None, 
                                    delta_color="normal" if article.sentiment == "neutral" else "inverse")
                        st.link_button("Read Full Article", article.url)
            
        except Exception as e:
            st.error(f"Error fetching news: {e}")

def fact_checker_interface():
    """Fact checker interface"""
    st.subheader("✅ Fact Checker")
    st.markdown("Enter a claim to verify using web search and analysis.")
    
    claim = st.text_area(
        "Claim to verify:",
        placeholder="Did Apple acquire OpenAI? / The new AI model has 100 trillion parameters...",
        height=100
    )
    
    sources_limit = st.slider("Max Sources to Check:", min_value=3, max_value=10, value=5)
    
    if st.button("🔍 Verify Claim", type="primary") and claim:
        try:
            request = FactCheckRequest(
                claim=claim,
                sources_limit=sources_limit
            )
            
            with st.spinner("Fact-checking claim..."):
                response = st.session_state.agents['fact_checker'].process(request)
            
            # Display verdict
            verdict_colors = {
                "True": "success",
                "False": "error", 
                "Partially True": "warning",
                "Unverified": "info"
            }
            
            verdict_color = verdict_colors.get(response.verdict, "info")
            
            if verdict_color == "success":
                st.success(f"✅ **Verdict: {response.verdict}**")
            elif verdict_color == "error":
                st.error(f"❌ **Verdict: {response.verdict}**")
            elif verdict_color == "warning":
                st.warning(f"⚠️ **Verdict: {response.verdict}**")
            else:
                st.info(f"❓ **Verdict: {response.verdict}**")
            
            # Confidence and summary
            st.metric("Confidence Score", f"{response.confidence_score:.1%}")
            st.write("**Summary:**")
            st.write(response.summary)
            
            # Sources
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("✅ Supporting Sources")
                if response.supporting_sources:
                    for source in response.supporting_sources:
                        with st.expander(source.title):
                            st.write(source.snippet)
                            st.caption(f"Credibility: {source.credibility_score:.1%}")
                            st.link_button("View Source", source.url)
                else:
                    st.write("No supporting sources found.")
            
            with col2:
                st.subheader("❌ Contradicting Sources")
                if response.contradicting_sources:
                    for source in response.contradicting_sources:
                        with st.expander(source.title):
                            st.write(source.snippet)
                            st.caption(f"Credibility: {source.credibility_score:.1%}")
                            st.link_button("View Source", source.url)
                else:
                    st.write("No contradicting sources found.")
            
        except Exception as e:
            st.error(f"Error fact-checking claim: {e}")

def news_summarizer_interface():
    """News summarizer interface"""
    st.subheader("✍️ News Summarizer")
    st.markdown("Paste a news article or text to get a concise summary.")
    
    article_text = st.text_area(
        "Article Text:",
        placeholder="Paste the full article text here...",
        height=200
    )
    
    col1, col2 = st.columns(2)
    with col1:
        max_length = st.slider("Summary Max Length (words):", min_value=50, max_value=500, value=200)
    with col2:
        summary_type = st.selectbox("Summary Type:", ["bullet_points", "paragraph"])
    
    if st.button("📝 Generate Summary", type="primary") and article_text:
        try:
            request = SummarizeRequest(
                article_text=article_text,
                max_length=max_length,
                summary_type=summary_type
            )
            
            with st.spinner("Generating summary..."):
                response = st.session_state.agents['news_summarizer'].process(request)
            
            # Display metrics
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Original Words", response.word_count_original)
            with col2:
                st.metric("Summary Words", response.word_count_summary)
            with col3:
                st.metric("Compression Ratio", f"{response.compression_ratio:.1%}")
            
            # Display summary
            st.subheader("📄 Summary")
            st.write(response.summary)
            
            # Display key points
            if response.key_points:
                st.subheader("🔑 Key Points")
                for i, point in enumerate(response.key_points, 1):
                    st.write(f"{i}. {point}")
            
        except Exception as e:
            st.error(f"Error generating summary: {e}")

def main():
    """Main application function"""
    display_header()
    
    # Sidebar navigation
    page = display_sidebar()
    
    st.markdown("---")
    
    # Route to appropriate interface
    if page == "💬 Chat":
        chat_interface()
    elif page == "📈 Trending News":
        trending_news_interface()
    elif page == "✅ Fact Checker":
        fact_checker_interface()
    elif page == "✍️ News Summarizer":
        news_summarizer_interface()

if __name__ == "__main__":
    main()
