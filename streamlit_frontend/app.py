import streamlit as st
import subprocess
import os

st.set_page_config(page_title="Green Finance Auditor", page_icon="🌱")
st.title("🌱 Green Finance Auditor")

# Added 'key' to prevent duplicate ID error
report = st.text_area("Paste Corporate Sustainability Report:", height=200, key="audit_text_input")

if st.button("Run Audit"):
    if report:
        java_path = os.path.abspath("../java_backend")
        process = subprocess.Popen(
            ['java', '-cp', java_path, 'GreenAuditor', report],
            stdout=subprocess.PIPE, text=True
        )
        out, err = process.communicate()
        
        for line in out.splitlines():
            if ":" in line:
                label, val = line.split(":")
                st.metric(label, f"{val}%")
    else:
        st.warning("Please paste some text first!")