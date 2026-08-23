# pyrefly: ignore [missing-import]
import streamlit as st
from agent.graph import build_research_graph
from memory.conversation_memory import conversation_memory
# pyrefly: ignore [missing-import]
from langchain_core.messages import HumanMessage, AIMessage

# Initialize graph
@st.cache_resource
def get_agent_graph():
    return build_research_graph()

graph = get_agent_graph()

# Page config
st.set_page_config(
    page_title="DStarix AI Research Assistant",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling (Premium Dark Mode & Glassmorphism Theme)
st.markdown("""
    <style>
    /* Global styles */
    .stApp {
        background: linear-gradient(135deg, #0f0c20 0%, #15102a 50%, #090714 100%);
        color: #e2e8f0;
        font-family: 'Inter', sans-serif;
    }
    
    /* Header styling */
    .header-container {
        text-align: center;
        padding: 2.5rem 1rem;
        background: rgba(255, 255, 255, 0.03);
        border-radius: 16px;
        border: 1px rgba(255, 255, 255, 0.05) solid;
        backdrop-filter: blur(10px);
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    }
    .main-title {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(90deg, #818cf8 0%, #c084fc 50%, #e879f9 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    .subtitle {
        color: #94a3b8;
        font-size: 1.1rem;
        font-weight: 300;
    }
    
    /* Chat message container card style */
    .chat-bubble {
        padding: 1.25rem;
        border-radius: 12px;
        margin-bottom: 1rem;
        border: 1px solid rgba(255, 255, 255, 0.05);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.15);
    }
    .user-bubble {
        background-color: rgba(129, 140, 248, 0.08);
        border-left: 4px solid #818cf8;
    }
    .ai-bubble {
        background-color: rgba(192, 132, 252, 0.08);
        border-left: 4px solid #c084fc;
    }
    
    /* Expander customization */
    .streamlit-expanderHeader {
        background-color: rgba(255, 255, 255, 0.03) !important;
        border: 1px rgba(255, 255, 255, 0.05) solid !important;
        border-radius: 8px !important;
    }
    
    /* Button custom hover transition */
    .stButton>button {
        background: linear-gradient(90deg, #6366f1 0%, #a855f7 100%) !important;
        color: white !important;
        border: none !important;
        padding: 0.5rem 1.5rem !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        transition: transform 0.2s, box-shadow 0.2s !important;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 20px rgba(168, 85, 247, 0.4) !important;
    }
    </style>
""", unsafe_allow_html=True)

# Header Section
st.markdown("""
    <div class="header-container">
        <h1 class="main-title">🌌 DStarix AI Research Assistant</h1>
        <p class="subtitle">An advanced context-aware, multi-source agentic research dashboard.</p>
    </div>
""", unsafe_allow_html=True)

# Sidebar Configuration
with st.sidebar:
    st.markdown("### ⚙️ Session Settings")
    
    # Session Selection / Creation
    session_id = st.text_input("Session ID", value="default-research-session").strip()
    
    # Mode selection information
    st.markdown("---")
    st.markdown("### 🤖 Agent System Specs")
    st.info("""
    - **Language Model**: Groq `openai/gpt-oss-120b` (120 Billion Parameters)
    - **Search Engine**: Tavily Advanced Search Depth API (Semantic expansion enabled)
    - **Memory System**: Context-aware SQL memory sessions
    """)
    
    # Clear Memory button
    if st.button("🗑️ Clear Chat Memory", use_container_width=True):
        conversation_memory.clear(session_id)
        st.success(f"Memory for session '{session_id}' cleared!")
        st.rerun()

# Load history
conversation_history = conversation_memory.get_history(session_id)

# Display Chat Messages
st.markdown("### 💬 Conversation")
if not conversation_history:
    st.info("No active conversation in this session yet. Ask a question below to start research!")
else:
    for msg in conversation_history:
        if msg.type == "human":
            st.markdown(
                f'<div class="chat-bubble user-bubble">🧑 <b>You:</b><br>{msg.content}</div>',
                unsafe_allow_html=True
            )
        elif msg.type == "ai":
            st.markdown(
                f'<div class="chat-bubble ai-bubble">🤖 <b>Assistant:</b><br>{msg.content}</div>',
                unsafe_allow_html=True
            )

# User Query Input
st.markdown("---")
user_query = st.chat_input("Type your question or query here...")

if user_query:
    # Immediately render user question
    st.markdown(
        f'<div class="chat-bubble user-bubble">🧑 <b>You:</b><br>{user_query}</div>',
        unsafe_allow_html=True
    )
    
    # Invoke Agent Graph with status updates
    with st.spinner("🧠 Routing query and gathering facts..."):
        try:
            # Trigger graph execution
            result = graph.invoke({
                "session_id": session_id,
                "question": user_query
            })
            
            # Extract routing and steps
            route = result.get("route", "chat")
            queries = result.get("research_queries", [])
            research_results = result.get("research_results", [])
            final_answer = result.get("final_answer", "")
            
            # Visualise internal thinking based on routed category
            if route == "research":
                st.toast("Routed to Research workflow!", icon="🔍")
                
                # Expandable query planning details
                if queries:
                    with st.expander("🔮 Research Planner Node (Generated Queries)", expanded=False):
                        st.markdown("**Search Queries Formulated:**")
                        for idx, q in enumerate(queries, 1):
                            st.write(f"{idx}. `{q}`")
                
                # Expandable raw search results
                if research_results:
                    with st.expander(f"📥 Search Node (Fetched {len(research_results)} raw results)", expanded=False):
                        for idx, r in enumerate(research_results, 1):
                            st.markdown(f"**Result {idx}: {r.get('title', 'Untitled')}**")
                            st.write(r.get('content', ''))
                            st.markdown(f"*Source: [{r.get('url')}]({r.get('url')})*")
                            st.markdown("---")
            
            elif route == "tool":
                st.toast("Routed to Calculator Tool node!", icon="🧮")
                tool_name = result.get("tool_name")
                tool_input = result.get("tool_input")
                tool_result = result.get("tool_result")
                with st.expander("🧮 Executed Tool Execution Logs", expanded=False):
                    st.write(f"**Tool:** `{tool_name}`")
                    st.write(f"**Arguments:** `{tool_input}`")
                    st.write(f"**Result:** `{tool_result}`")
            
            # Print Assistant Response
            st.markdown(
                f'<div class="chat-bubble ai-bubble">🤖 <b>Assistant:</b><br>{final_answer}</div>',
                unsafe_allow_html=True
            )
            
            # Force UI rerun to update page history
            st.rerun()

        except Exception as e:
            st.error(f"An error occurred during workflow execution: {e}")
