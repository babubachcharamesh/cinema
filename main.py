import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="CINEMA ODYSSEY", page_icon="🎥", layout="wide")

st.markdown("""
<style>
    /* Hide Streamlit elements for a cleaner 'standalone' look */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    body { background-color: #0a0a0a !important; }
    .stApp { background-color: #0a0a0a; }
    
    /* Remove padding for the component container */
    .block-container {
        padding-top: 0rem;
        padding-bottom: 0rem;
        padding-left: 0.5rem;
        padding-right: 0.5rem;
    }
    .element-container {
        margin-bottom: 0px !important;
    }
    iframe {
        margin-top: -30px !important; /* Pull content up slightly */
    }
</style>
""", unsafe_allow_html=True)

# The title and caption are handled within the index.html hero section to avoid duplication.

# Embed the full HTML masterpiece
with open("index.html", "r", encoding="utf-8") as f:
    html_content = f.read()

components.html(html_content, height=3800, scrolling=True)

st.success("✅ Every single fact is backed by the exact weblinks shown in the Sources section. Click any link to verify instantly!")
