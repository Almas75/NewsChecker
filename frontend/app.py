import streamlit as st
import requests

# Set page configuration
st.set_page_config(
    page_title="Fake News Detector",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .description {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .result-box {
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
        text-align: center;
        font-size: 1.5rem;
        font-weight: bold;
    }
    .footer {
        text-align: center;
        margin-top: 3rem;
        color: #999;
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar with information
with st.sidebar:
    st.header("ℹ️ About")
    st.write("""
    This app uses machine learning to detect fake news articles.
    Enter any news text and get an instant prediction!
    
    **Features:**
    - Real-time analysis
    - FastAPI backend
    - Streamlit frontend
    """)
    

# Main content
st.markdown('<h1 class="main-header">📰 Fake News Detector</h1>', unsafe_allow_html=True)
st.markdown('<p class="description">Enter news text below to check if it\'s real or fake news</p>', unsafe_allow_html=True)

# Create columns for layout
col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("🔍 Input")
    input_text = st.text_area(
        "Paste your news article here:",
        height=200,
        placeholder="Enter the news text you want to verify..."
    )
    
    check_button = st.button("🔍 Check News", type="primary", use_container_width=True)

with col2:
    st.subheader("📋 Results")
    if 'result' not in st.session_state:
        st.session_state.result = None
    
    if check_button:
        if input_text.strip() == "":
            st.warning("⚠️ Please enter some text to check!")
        else:
            with st.spinner("Analyzing..."):
                try:
                    response = requests.post(
                        "http://127.0.0.1:8000/predict",
                        json={"text": input_text}
                    )
                    
                    result = response.json()
                    st.session_state.result = result["prediction"]
                    
                    if result["prediction"] == "Real News":
                        st.markdown('<div class="result-box" style="background-color: #d4edda; color: #155724; border: 1px solid #c3e6cb;">✅ REAL NEWS<br><small>High confidence</small></div>', unsafe_allow_html=True)
                    else:
                        st.markdown('<div class="result-box" style="background-color: #f8d7da; color: #721c24; border: 1px solid #f5c6cb;">❌ FAKE NEWS<br><small>Detected misinformation</small></div>', unsafe_allow_html=True)
                        
                except requests.exceptions.RequestException:
                    st.error("⚠️ Backend not running! Please start the FastAPI server first.")
                except Exception as e:
                    st.error(f"⚠️ An error occurred: {str(e)}")
    
    if st.session_state.result:
        st.success(f"Last checked: {st.session_state.result}")

# Footer
st.markdown('<div class="footer">Built with ❤️ using FastAPI & Streamlit | © 2024 Fake News Detector</div>', unsafe_allow_html=True)
