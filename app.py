import streamlit as st
from crew import run_research_crew

# Set up the Streamlit page layout and title
st.set_page_config(
    page_title="AI Research Assistant", 
    page_icon="🌌", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for a vibrant, 3D Claymorphism & Glass look
st.markdown("""
<style>
    /* Global Typography */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');
    html, body, [class*="css"]  {
        font-family: 'Outfit', sans-serif;
    }
    
    /* Vibrant Animated Mesh Gradient Background */
    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(-45deg, #ee7752, #e73c7e, #23a6d5, #23d5ab);
        background-size: 400% 400%;
        animation: gradientBG 15s ease infinite;
        color: #ffffff;
    }
    [data-testid="stHeader"] {
        background-color: transparent;
    }
    
    /* Header Styling with 3D Text Effect */
    h1 {
        font-weight: 800;
        color: #ffffff;
        text-shadow: 2px 2px 0px #e73c7e, 4px 4px 0px rgba(0,0,0,0.15);
        margin-bottom: 0px;
        padding-bottom: 20px;
        letter-spacing: 1px;
    }
    
    /* Sidebar Styling - Frosted White Glass */
    [data-testid="stSidebar"] {
        background: rgba(255, 255, 255, 0.15) !important;
        backdrop-filter: blur(20px) !important;
        -webkit-backdrop-filter: blur(20px) !important;
        border-right: 2px solid rgba(255, 255, 255, 0.3);
        box-shadow: 5px 0 30px rgba(0,0,0,0.1);
    }
    [data-testid="stSidebar"] h2 {
        color: #ffffff;
        font-weight: 800;
        margin-top: 20px;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.2);
    }
    .sidebar-info {
        font-size: 0.95em;
        line-height: 1.5;
        color: rgba(255, 255, 255, 0.9);
        font-weight: 500;
        margin-top: 10px;
        padding: 10px;
        background: rgba(0,0,0,0.1);
        border-radius: 12px;
    }

    /* Input Field Styling - 3D Claymorphism */
    .stTextInput > div > div > input {
        border-radius: 20px;
        border: 2px solid rgba(255,255,255,0.4) !important;
        padding: 16px 24px;
        font-size: 1.15em;
        background: rgba(255, 255, 255, 0.15) !important;
        color: #ff0000 !important; /* Make the typed text RED */
        font-weight: 800 !important;
        /* Claymorphism shadows: outer drop shadow + inner light highlight + inner dark shadow */
        box-shadow: 8px 8px 16px rgba(0,0,0,0.1), 
                    -8px -8px 16px rgba(255,255,255,0.1),
                    inset 2px 2px 4px rgba(255,255,255,0.3),
                    inset -2px -2px 4px rgba(0,0,0,0.1) !important;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
    }
    .stTextInput > div > div > input:focus {
        background: rgba(255, 255, 255, 0.25) !important;
        box-shadow: 12px 12px 20px rgba(0,0,0,0.15), 
                    -12px -12px 20px rgba(255,255,255,0.2),
                    inset 2px 2px 4px rgba(255,255,255,0.5),
                    inset -2px -2px 4px rgba(0,0,0,0.1) !important;
        border-color: #ffffff !important;
    }
    /* Change placeholder color */
    .stTextInput > div > div > input::placeholder {
        color: rgba(255,255,255,0.7);
    }

    /* Button Styling - Vibrant 3D Pop */
    .stButton > button {
        background: #ffffff;
        color: #e73c7e;
        border: none;
        padding: 14px 28px;
        border-radius: 20px;
        font-weight: 800;
        font-size: 1.15em;
        width: 100%;
        /* 3D pushable button effect */
        box-shadow: 0px 8px 0px #b82a5f, 
                    0px 15px 20px rgba(0,0,0,0.2);
        transition: all 0.1s ease;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .stButton > button:hover {
        transform: translateY(2px);
        box-shadow: 0px 6px 0px #b82a5f, 
                    0px 10px 15px rgba(0,0,0,0.2);
        color: #e73c7e;
    }
    .stButton > button:active {
        transform: translateY(8px);
        box-shadow: 0px 0px 0px #b82a5f, 
                    0px 2px 5px rgba(0,0,0,0.2);
    }
    
    /* Expander / Report Card Styling - Thick Glass */
    .streamlit-expanderHeader {
        background: rgba(255, 255, 255, 0.2);
        backdrop-filter: blur(15px);
        border: 2px solid rgba(255,255,255,0.3);
        border-radius: 16px;
        color: #ffffff;
        font-weight: 700;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    }
    div[data-testid="stExpander"] div[role="button"] p {
        font-size: 1.2rem;
    }
    div[data-testid="stExpanderDetails"] {
        background: rgba(0, 0, 0, 0.2);
        border-radius: 0 0 16px 16px;
        border: 2px solid rgba(255,255,255,0.1);
        border-top: none;
        padding: 20px;
    }
    
    /* Info/Success/Warning Boxes */
    .stAlert {
        border-radius: 16px;
        border: 2px solid rgba(255,255,255,0.3);
        background: rgba(255, 255, 255, 0.2) !important;
        backdrop-filter: blur(10px);
        box-shadow: 8px 8px 24px rgba(0, 0, 0, 0.15);
        color: #ffffff;
        font-weight: 600;
    }
    
    /* Text formatting inside report */
    .stMarkdown p {
        font-size: 1.1em;
        line-height: 1.6;
    }
    .stMarkdown h3 {
        color: #ffffff;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.2);
        border-bottom: 2px solid rgba(255,255,255,0.2);
        padding-bottom: 8px;
    }
</style>
""", unsafe_allow_html=True)

# ----------------- SIDEBAR -----------------
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/8636/8636838.png", width=80)
    st.markdown("## Multi-Agent Team")
    st.markdown("""
    <div class="sidebar-info">
    Meet your autonomous AI workforce powered by CrewAI and Google Gemini:
    </div>
    <br>
    """, unsafe_allow_html=True)
    
    st.markdown("🕵️ **Agent 1: Researcher**")
    st.caption("Gathers cutting-edge data.")
    
    st.markdown("✍️ **Agent 2: Writer**")
    st.caption("Drafts structured content.")
    
    st.markdown("🧐 **Agent 3: Reviewer**")
    st.caption("Polishes and refines the report.")
    
    st.divider()
    st.markdown("<div class='sidebar-info'>Built for AI engineering demonstrations.</div>", unsafe_allow_html=True)

# ----------------- MAIN CONTENT -----------------
st.title("🌌 AI Research Intelligence")
st.markdown("<p style='font-size: 1.2em; color: #A0A5B1;'>Enter any topic and let a specialized team of AI agents research, write, and polish a comprehensive report for you.</p>", unsafe_allow_html=True)

# Main container for layout
container = st.container()

with container:
    st.markdown("<br>", unsafe_allow_html=True)
    # Input section for the user with columns for centering
    col1, col2 = st.columns([3, 1])
    
    with col1:
        topic = st.text_input("", placeholder="e.g., The Impact of Quantum AI on Medicine", label_visibility="collapsed")
        
    with col2:
        generate_btn = st.button("🚀 Initialise Agents")

st.markdown("<br>", unsafe_allow_html=True)

# Processing Logic
if generate_btn:
    if not topic.strip():
        st.warning("⚠️ Please enter a specific research topic to begin.")
    else:
        # Progress indication
        status_container = st.container()
        with status_container:
            st.info(f"**Target Acquired:** {topic}")
            
            # Use columns to show an active, dynamic state
            status_col1, status_col2 = st.columns([1, 10])
            with status_col1:
                st.spinner()
            with status_col2:
                st.markdown("> **Active Protocol:** Agents are currently navigating data streams, synthesizing information, and drafting the final response. This usually takes 30-60 seconds...")
            
            # The actual call
            try:
                result = run_research_crew(topic)
                
                # Clear the status message and show success
                status_container.empty()
                
                st.balloons()
                st.success("✅ Protocol Complete! Report generated successfully.")
                
                # Display the result in a nice expander or tabs
                st.markdown("### 📄 Executive Summary")
                st.markdown(result)
                
                with st.expander("View System Architecture"):
                    st.code("""
flowchart LR
    User[User Input] --> R(Research Agent)
    R --> W(Writer Agent)
    W --> E(Editor Agent)
    E --> Output[Final Report]
                    """, language="mermaid")
                    
            except Exception as e:
                status_container.empty()
                st.error(f"❌ A system error occurred: {e}")
                st.caption("Please ensure your GOOGLE_API_KEY is correctly configured.")

# Footer
st.markdown("<br><br><br><div style='text-align: center; color: #666;'>Powered by CrewAI, Gemini, and Streamlit</div>", unsafe_allow_html=True)
