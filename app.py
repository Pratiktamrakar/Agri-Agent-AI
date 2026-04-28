import streamlit as st
from Farming_Guide_AI import farming_agent

# 1. Page Configuration
st.set_page_config(
    page_title="Agri-Agent AI | Enterprise", 
    page_icon="🌱", 
    layout="centered"
)

# 2. Custom CSS for Premium Look
st.markdown("""
<style>
    /* Main background and text */
    .stApp {
        background-color: #0E1117;
        color: #FAFAFA;
    }
    
    /* Input box styling */
    .stTextInput input {
        border-radius: 10px;
        border: 1px solid #4CAF50;
        padding: 15px;
        font-size: 16px;
    }
    
    /* Button styling */
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 10px;
        padding: 10px 24px;
        font-size: 18px;
        font-weight: bold;
        transition: 0.3s;
        border: none;
    }
    
    .stButton>button:hover {
        background-color: #45a049;
        transform: scale(1.02);
    }
    
    /* Report Card styling */
    .report-box {
        background-color: #1E2127;
        padding: 25px;
        border-radius: 15px;
        border-left: 5px solid #4CAF50;
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    
    /* Footer styling */
    .footer {
        text-align: center;
        padding-top: 50px;
        color: #888;
        font-size: 14px;
    }
    .footer span {
        color: #4CAF50;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# 3. Header Section
st.markdown("<h1 style='text-align: center; color: #4CAF50;'>🌱 Agri-Agent AI</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 18px; color: #ccc;'>Enterprise Strategic Farming Intelligence</p>", unsafe_allow_html=True)
st.markdown("---")

# 4. Input Section
st.write("### 🔍 Define Your Agricultural Target")
query = st.text_input("", placeholder="e.g., High-Yield Organic Tomatoes in Red Soil...")

# 5. Action Logic
if st.button("Generate Executive Strategy 🚀", use_container_width=True):
    if query:
        with st.spinner("🤖 Autonomous Agents are researching and synthesizing data..."):
            try:
                # Backend Trigger
                result = farming_agent.invoke({"query": query})
                
                st.success("✅ Intelligence Report Generated Successfully!")
                
                # Premium Report Container
                st.markdown("<div class='report-box'>", unsafe_allow_html=True)
                st.markdown(result["final_report"])
                st.markdown("</div>", unsafe_allow_html=True)
                
            except Exception as e:
                st.error(f"⚠️ Error in synthesis: {e}")
    else:
        st.warning("⚠️ Please define a target crop to begin.")

# 6. Footer (Your Signature)
st.markdown("---")
st.markdown("""
<div class='footer'>
    Designed for Enterprise Agricultural Decision Making.<br>
    Engineered by <span>Pratik Tamrakar</span>
</div>
""", unsafe_allow_html=True)