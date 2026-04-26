import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/analyze"

st.set_page_config(page_title="AI Talent Scout", layout="centered")

st.title("🤖 AI Talent Scout")
st.subheader("Smart Candidate Matching & Engagement System 🚀")

# -----------------------------
# INPUT SECTION
# -----------------------------
st.markdown("### 📄 Enter Job Description")
jd = st.text_area("Job Description", height=150)

st.markdown("### 👤 Enter Candidate Skills (optional)")
candidate_skills = st.text_input("Skills (comma separated)")

st.markdown("### 📂 Upload Candidate Resumes")
uploaded_files = st.file_uploader(
    "Upload Candidate Resumes (multiple allowed)",
    accept_multiple_files=True,
    type=["txt"]
)

# -----------------------------
# ANALYZE BUTTON
# -----------------------------
if st.button("Analyze 🚀"):

    if not jd.strip():
        st.error("Please enter a Job Description")

    else:
        resumes_text = []

        if uploaded_files:
            for file in uploaded_files:
                resumes_text.append(file.read().decode("utf-8"))

        data = {
            "description": jd,
            "candidate_skills": candidate_skills,
            "resumes": resumes_text
        }

        try:
            response = requests.post(API_URL, json=data)

            if response.status_code == 200:
                result = response.json()

                st.success("Analysis Complete ✅")

                for idx, c in enumerate(result["ranked_candidates"], start=1):
                    st.markdown(f"## 🏆 Rank #{idx}: {c['name']}")

                    col1, col2, col3 = st.columns(3)

                    col1.metric("Match Score", f"{c['match_score']}%")
                    col2.metric("Interest Score", f"{c['interest_score']}%")
                    col3.metric("Final Score", f"{c['final_score']}%")

                    st.markdown("### 🧠 Explainability")
                    st.write("✅ Matched Skills:", c["matched"])
                    st.write("❌ Missing Skills:", c["missing"])

                    st.markdown("---")

            else:
                st.error("Error from backend")

        except:
            st.error("❌ Cannot connect to backend. Make sure FastAPI is running.")