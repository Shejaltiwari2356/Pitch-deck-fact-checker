import streamlit as st
import os
import time
from src.main import run_pipeline

st.set_page_config(page_title="Fact-Checker", layout="wide")
st.title("🕵️‍♂️ Pitch Deck Fact-Checker")

uploaded_file = st.file_uploader("Upload PPTX or PDF", type=['pdf', 'pptx'])

if uploaded_file:
    save_path = os.path.join("data", "input", uploaded_file.name)
    os.makedirs(os.path.join("data", "input"), exist_ok=True)
    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    if st.button("🚀 Start Analysis"):
        with st.status("🤖 Agent Researching...") as status:
            run_pipeline(uploaded_file.name)
            base_name = os.path.splitext(uploaded_file.name)[0]
            report_path = os.path.join("data", "output", f"report_{base_name}.txt")
            
            if os.path.exists(report_path):
                status.update(label="✅ Complete!", state="complete")
                with open(report_path, "r", encoding="utf-8") as f:
                    st.markdown(f"```text\n{f.read()}\n```")
            else:
                st.error("Report not found.")