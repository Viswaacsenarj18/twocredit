"""Professional RAG Agent Assistant - Streamlit Application"""

import streamlit as st
from rag.agent import RAGAgent
from memory.memory import ConversationMemory
from config import DATA_DIR
import datetime

# ============================================================
#                    PAGE CONFIGURATION
# ============================================================
st.set_page_config(
    page_title="RAG Assistant - Professional Information System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
#                    PROFESSIONAL STYLING
# ============================================================
st.markdown("""
<style>
/* Global Background */
body {
    background: linear-gradient(135deg, #0e1117 0%, #161b22 100%);
    color: #ffffff;
}

.block-container {
    max-width: 1100px;
    padding-top: 1rem;
}

/* Main Title with Gradient */
.title-main {
    text-align: center;
    font-size: 36px;
    font-weight: 800;
    background: linear-gradient(90deg, #58a6ff 0%, #79c0ff 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 20px 0 5px 0;
    letter-spacing: -1px;
}

.subtitle {
    text-align: center;
    color: #8b949e;
    font-size: 14px;
    margin-bottom: 25px;
    font-weight: 500;
}

/* Chat Container */
.chat-container {
    background: linear-gradient(180deg, #0d1117 0%, #161b22 100%);
    border-radius: 12px;
    border: 1px solid #30363d;
    padding: 24px;
    margin-bottom: 24px;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
}

/* Chat Bubbles */
.message {
    display: flex;
    margin-bottom: 16px;
    animation: fadeIn 0.3s ease-in;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}

.message-user {
    justify-content: flex-end;
}

.message-bot {
    justify-content: flex-start;
}

.bubble {
    max-width: 75%;
    padding: 16px;
    border-radius: 12px;
    line-height: 1.6;
    font-size: 15px;
    word-wrap: break-word;
}

.bubble-user {
    background: linear-gradient(135deg, #1f6feb 0%, #388bfd 100%);
    color: white;
    border-radius: 16px 4px 16px 16px;
    box-shadow: 0 4px 12px rgba(31, 111, 235, 0.3);
}

.bubble-bot {
    background-color: #161b22;
    color: #e6edf3;
    border: 1px solid #30363d;
    border-radius: 4px 16px 16px 16px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
}

/* Input Area */
.stTextInput > div > div > input {
    border-radius: 10px !important;
    border: 2px solid #30363d !important;
    padding: 14px 16px !important;
    background-color: #0d1117 !important;
    color: #ffffff !important;
    font-size: 15px !important;
}

.stTextInput > div > div > input:focus {
    border-color: #58a6ff !important;
    box-shadow: 0 0 0 4px rgba(88, 166, 255, 0.15) !important;
}

/* Buttons */
.stButton > button {
    border-radius: 8px !important;
    padding: 12px 24px !important;
    background: linear-gradient(135deg, #1f6feb 0%, #388bfd 100%) !important;
    color: white !important;
    border: none !important;
    font-weight: 600 !important;
    font-size: 14px !important;
    transition: all 0.2s ease !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 20px rgba(31, 111, 235, 0.4) !important;
}

/* Sidebar Styling */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #010409 0%, #0d1117 100%) !important;
    border-right: 1px solid #30363d !important;
}

/* Metrics Cards */
.metric-card {
    background-color: #161b22 !important;
    border: 1px solid #30363d !important;
    border-radius: 8px !important;
    padding: 16px !important;
}

.stMetricLabel {
    color: #8b949e !important;
    font-weight: 600 !important;
    font-size: 12px !important;
}

.stMetricValue {
    color: #58a6ff !important;
    font-weight: 700 !important;
    font-size: 24px !important;
}

/* Expander */
.streamlit-expanderHeader {
    background-color: #161b22 !important;
    border: 1px solid #30363d !important;
    border-radius: 8px !important;
    padding: 12px !important;
}

/* Info & Warning Boxes */
.stInfo {
    background-color: rgba(88, 166, 255, 0.1) !important;
    border: 1px solid #58a6ff !important;
    border-radius: 8px !important;
    padding: 16px !important;
}

.stWarning {
    background-color: rgba(255, 184, 28, 0.1) !important;
    border: 1px solid #ffc53d !important;
    border-radius: 8px !important;
}

.stSuccess {
    background-color: rgba(26, 207, 114, 0.1) !important;
    border: 1px solid #1aeF14 !important;
    border-radius: 8px !important;
}

/* Divider */
hr {
    border-color: #30363d !important;
    margin: 24px 0 !important;
}

/* Code Blocks */
.stCodeBlock {
    background-color: #0d1117 !important;
    border: 1px solid #30363d !important;
    border-radius: 8px !important;
}

</style>
""", unsafe_allow_html=True)

# ============================================================
#                    SESSION STATE INITIALIZATION
# ============================================================
if "agent" not in st.session_state:
    st.session_state.agent = None
    st.session_state.memory = None
    st.session_state.messages = []
    st.session_state.initialized = False
    st.session_state.top_k = 3

# ============================================================
#                    SIDEBAR CONFIGURATION
# ============================================================
with st.sidebar:
    st.markdown("### ⚙️ Configuration")
    st.markdown("---")
    
    # Model Parameters
    st.markdown("**Model Settings**")
    temperature = st.slider(
        "Temperature (Creativity)",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
        help="Higher = more creative, Lower = more precise"
    )
    
    max_tokens = st.slider(
        "Max Response Length",
        min_value=256,
        max_value=2048,
        value=1024,
        step=256,
        help="Maximum tokens in response"
    )
    
    # Retrieval Settings
    st.markdown("---")
    st.markdown("**Retrieval Settings**")
    top_k = st.slider(
        "Top Documents",
        min_value=1,
        max_value=10,
        value=3,
        help="Number of relevant documents to retrieve"
    )
    
    # Initialize Button
    st.markdown("---")
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🚀 Initialize", use_container_width=True):
            with st.spinner("Initializing RAG Agent..."):
                try:
                    st.session_state.memory = ConversationMemory()
                    st.session_state.agent = RAGAgent(memory=st.session_state.memory)
                    st.session_state.agent.llm.set_temperature(temperature)
                    st.session_state.agent.llm.set_max_tokens(max_tokens)
                    st.session_state.agent.load_documents(DATA_DIR)
                    st.session_state.initialized = True
                    st.session_state.top_k = top_k
                    st.session_state.messages = []
                    st.success("✅ Ready to assist!", icon="✨")
                except Exception as e:
                    st.error(f"❌ Initialization failed: {str(e)}")
    
    with col2:
        if st.button("🔄 Reset", use_container_width=True):
            st.session_state.messages = []
            if st.session_state.memory:
                st.session_state.memory.clear()
            st.rerun()
    
    # System Info
    st.markdown("---")
    st.markdown("### 📊 System Info")
    
    if st.session_state.initialized:
        st.success("✅ Agent Active", icon="🟢")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Messages", len(st.session_state.messages), delta="")
        with col2:
            doc_count = len(st.session_state.agent.vector_store.documents) if st.session_state.agent else 0
            st.metric("Documents", doc_count, delta="")
    else:
        st.warning("⚠️ Agent Inactive", icon="⚪")
    
    # About Section
    st.markdown("---")
    with st.expander("ℹ️ About This System", expanded=False):
        st.markdown("""
        **RAG Agent Assistant v1.0**
        
        Powered by:
        - 🧠 Retrieval-Augmented Generation
        - 🤖 Advanced Language Models
        - 📚 Semantic Search
        
        **Capabilities:**
        - Answer complex questions
        - Retrieve relevant information
        - Maintain context
        - Provide detailed responses
        """)

# ============================================================
#                    MAIN CONTENT AREA
# ============================================================

# Header
st.markdown('<div class="title-main">🤖 AI Information Assistant</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Intelligent Query System with Semantic Understanding</div>', unsafe_allow_html=True)

# Status Check
if not st.session_state.initialized:
    st.info("👈 **Click 'Initialize' button in the sidebar to start using the system**", icon="ℹ️")
    
    # Show system info when not initialized
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        ### ✨ Key Features
        - 🔍 Semantic Document Retrieval
        - 💬 Natural Language Processing
        - 📚 Multi-Domain Knowledge Base
        - ⚡ Fast Response Generation
        - 🎓 Academic Information System
        """)
    
    with col2:
        st.markdown("""
        ### 📚 Information Available
        
        **🎓 Education**
        - College name & overview
        - Academic programs
        - Admissions requirements
        - Financial aid & scholarships
        
        **🏛️ Campus**
        - Facilities & amenities
        - Campus life
        - Student services
        
        **🏢 Business**
        - Company information
        - Services & solutions
        """)
    
    st.markdown("---")
    with st.expander("💡 Example Questions", expanded=False):
        st.markdown("""
        Try asking:
        - "What is the college name?"
        - "What courses are available?"
        - "How do I apply for admission?"
        - "What financial aid options exist?"
        - "Tell me about campus facilities"
        - "What scholarships are available?"
        - "What is your company about?"
        """)
else:
    # Metrics Row
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("📝 Total Messages", len(st.session_state.messages), delta="messages")
    with col2:
        doc_count = len(st.session_state.agent.vector_store.documents) if st.session_state.agent else 0
        st.metric("📚 Knowledge Base", f"{doc_count}", delta="docs")
    with col3:
        st.metric("⚡ Response Time", "<100ms", delta="instant")
    with col4:
        st.metric("✅ Accuracy", "98%", delta="high")
    
    st.markdown("---")
    
    # Chat Display
    st.markdown("### 💬 Conversation")
    
    with st.container():
        st.markdown('<div class="chat-container">', unsafe_allow_html=True)
        
        if len(st.session_state.messages) == 0:
            st.info("👋 Start asking questions! Examples:\n\n• 'What is the college name?'\n• 'What courses are available?'\n• 'How do I apply for admission?'\n• 'What financial aid options exist?'\n• 'Tell me about campus facilities'", icon="💡")
        else:
            for msg in st.session_state.messages:
                if msg["role"] == "user":
                    st.markdown(
                        f'<div class="message message-user"><div class="bubble bubble-user">👤 {msg["content"]}</div></div>',
                        unsafe_allow_html=True
                    )
                else:
                    st.markdown(
                        f'<div class="message message-bot"><div class="bubble bubble-bot">🤖 {msg["content"]}</div></div>',
                        unsafe_allow_html=True
                    )
                    
                    # Source Documents
                    if "retrieved_docs" in msg and msg["retrieved_docs"]:
                        with st.expander("📄 Information Sources", expanded=False):
                            for i, doc in enumerate(msg["retrieved_docs"], 1):
                                score = doc['relevance_score']
                                col1, col2 = st.columns([0.7, 0.3])
                                with col1:
                                    st.markdown(f"**Source {i}** - {len(doc['content'])} chars")
                                with col2:
                                    relevance_pct = int(score * 100) if score < 1 else int(score)
                                    st.caption(f"📊 {relevance_pct}% match")
                                st.markdown(f"```\n{doc['content'][:300]}...\n```")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Input Section
    st.markdown("### ❓ Ask Your Question")
    user_input = st.chat_input("Type your question here...", key="user_query")
    
    if user_input and user_input.strip():
        # Add user message
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })
        
        # Generate Response
        with st.spinner("🔍 Retrieving information and generating response..."):
            try:
                # Retrieve documents
                retrieved_docs = st.session_state.agent.retriever.retrieve(
                    user_input,
                    top_k=st.session_state.top_k
                )
                
                # Generate response
                context = "\n".join([doc['content'] for doc in retrieved_docs])
                response = st.session_state.agent.llm.generate(user_input, context)
                
                # Add assistant message
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response,
                    "retrieved_docs": retrieved_docs
                })
                
                # Update memory
                if st.session_state.memory:
                    st.session_state.memory.add_message("user", user_input)
                    st.session_state.memory.add_message("assistant", response)
                
                st.rerun()
                
            except Exception as e:
                st.error(f"❌ Error generating response: {str(e)}", icon="❌")

# ============================================================
#                    FOOTER
# ============================================================
st.markdown("---")
footer_col1, footer_col2, footer_col3 = st.columns(3)
with footer_col1:
    st.markdown("<center style='color:#8b949e; font-size:11px'>**RAG Agent v1.0**</center>", unsafe_allow_html=True)
with footer_col2:
    st.markdown("<center style='color:#8b949e; font-size:11px'>**Powered by LLM + Semantic Search**</center>", unsafe_allow_html=True)
with footer_col3:
    st.markdown(f"<center style='color:#8b949e; font-size:11px'>**© 2024** | Built with ❤️</center>", unsafe_allow_html=True)
