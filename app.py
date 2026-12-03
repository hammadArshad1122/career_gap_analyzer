"""CareerCompass AI - Streamlit entry point.

Phase 1 starter. The full dashboard will be implemented in Phase 2.
Run with: streamlit run app.py
"""
import streamlit as st

st.set_page_config(
    page_title="CareerCompass AI",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("🧭 CareerCompass AI")
st.subheader("Career Gap Analyzer")
st.write(
    "Understand your current skills, identify learning gaps, "
    "and build a practical career development roadmap."
)

st.info(
    "Phase 1 setup is ready. The profile form, AI analysis, roadmap, "
    "chatbot, and progress tracking will be added in the next phases."
)

with st.sidebar:
    st.header("Navigation")
    st.caption("Navigation pages will be enabled in Phase 2.")
    st.write("1. Home Dashboard")
    st.write("2. My Career Profile")
    st.write("3. Career Gap Analyzer")
    st.write("4. Learning Roadmap")
    st.write("5. Learning Resources")
    st.write("6. AI Career Advisor")
    st.write("7. Progress Tracker")
    st.write("8. Download Report")
    st.write("9. About Project")

st.markdown("---")
st.caption("Career guidance is AI-generated planning support, not an official employer assessment.")
