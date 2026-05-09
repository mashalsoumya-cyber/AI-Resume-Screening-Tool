import streamlit as st
import os
import pandas as pd
from src.extract_text import extract_text
from src.clean_text import clean_text
from src.matcher import extract_skills, calculate_similarity, get_decision

st.set_page_config(
    page_title="AI Resume Screening Tool",
    page_icon="🚀",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 45%, #111827 100%);
    color: white;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    max-width: 1350px;
}

.hero {
    background: linear-gradient(135deg, rgba(59,130,246,0.25), rgba(168,85,247,0.25));
    border: 1px solid rgba(255,255,255,0.15);
    padding: 35px;
    border-radius: 28px;
    text-align: center;
    box-shadow: 0 25px 60px rgba(0,0,0,0.35);
    margin-bottom: 30px;
}

.hero h1 {
    font-size: 46px;
    font-weight: 900;
    color: #ffffff;
    margin-bottom: 10px;
}

.hero p {
    font-size: 18px;
    color: #cbd5e1;
}

.glass-card {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.16);
    border-radius: 24px;
    padding: 25px;
    box-shadow: 0 20px 45px rgba(0,0,0,0.25);
    backdrop-filter: blur(14px);
}

.section-title {
    font-size: 25px;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 15px;
}

.info-box {
    background: rgba(59,130,246,0.18);
    border-left: 5px solid #38bdf8;
    padding: 15px;
    border-radius: 14px;
    color: #dbeafe;
    margin-top: 15px;
}

.metric-card {
    background: linear-gradient(135deg, #2563eb, #9333ea);
    border-radius: 22px;
    padding: 25px;
    text-align: center;
    box-shadow: 0 18px 40px rgba(0,0,0,0.35);
}

.metric-card h3 {
    color: #e0f2fe;
    font-size: 18px;
}

.metric-card h2 {
    color: white;
    font-size: 38px;
    margin: 0;
}

.stTextArea textarea {
    background-color: rgba(15,23,42,0.95) !important;
    color: white !important;
    border-radius: 18px !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
}

.stButton button {
    background: linear-gradient(90deg, #06b6d4, #3b82f6, #9333ea) !important;
    color: white !important;
    border: none !important;
    border-radius: 16px !important;
    padding: 14px !important;
    font-size: 18px !important;
    font-weight: 800 !important;
    box-shadow: 0 15px 35px rgba(59,130,246,0.35);
}

.stDownloadButton button {
    background: linear-gradient(90deg, #22c55e, #06b6d4) !important;
    color: white !important;
    border-radius: 16px !important;
    font-weight: 800 !important;
}

[data-testid="stFileUploader"] {
    background: rgba(15,23,42,0.9);
    padding: 18px;
    border-radius: 20px;
    border: 1px dashed rgba(255,255,255,0.35);
}

[data-testid="stDataFrame"] {
    border-radius: 20px;
    overflow: hidden;
}

.success-box {
    background: rgba(34,197,94,0.18);
    border: 1px solid rgba(34,197,94,0.4);
    padding: 16px;
    border-radius: 18px;
    color: #bbf7d0;
    font-weight: 700;
}

.footer {
    text-align: center;
    color: #94a3b8;
    margin-top: 35px;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>🚀 AI Automated Resume Screening Tool</h1>
    <p>Smart HR Tech dashboard for resume matching, candidate ranking, skill extraction, and CSV reporting.</p>
</div>
""", unsafe_allow_html=True)

top1, top2, top3 = st.columns(3)

with top1:
    st.markdown("""
    <div class="glass-card">
        <div class="section-title">⚡ Fast Screening</div>
        <p>Upload multiple resumes and rank candidates instantly using NLP-based matching.</p>
    </div>
    """, unsafe_allow_html=True)

with top2:
    st.markdown("""
    <div class="glass-card">
        <div class="section-title">🎯 Skill Matching</div>
        <p>Extracts important skills like Python, SQL, ML, Power BI, Excel, GitHub, and more.</p>
    </div>
    """, unsafe_allow_html=True)

with top3:
    st.markdown("""
    <div class="glass-card">
        <div class="section-title">📊 Recruiter Report</div>
        <p>Generates ranking table, visual score chart, and downloadable CSV report.</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")

left, right = st.columns([1, 1], gap="large")

with left:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📌 Job Description</div>', unsafe_allow_html=True)

    job_description = st.text_area(
        "Paste job description here",
        height=260,
        value="""We are hiring a Python Developer / Data Analyst Intern.

Required Skills:
Python, Pandas, NumPy, SQL, Excel, Machine Learning, Scikit-learn, Data Analysis, Visualization, GitHub

Responsibilities:
Analyze data, build ML models, create reports, clean datasets, and present insights."""
    )

    st.markdown('</div>', unsafe_allow_html=True)

with right:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📤 Upload Resumes</div>', unsafe_allow_html=True)

    uploaded_files = st.file_uploader(
        "Upload PDF, DOCX, or TXT resumes",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True
    )

    st.markdown("""
    <div class="info-box">
        💡 Upload multiple resumes to compare candidates and generate a professional ranking report.
    </div>
    """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

st.write("")

screen_btn = st.button("🔍 Screen Resumes Now", use_container_width=True)

if screen_btn:
    if not uploaded_files:
        st.warning("Please upload at least one resume.")
    else:
        os.makedirs("temp", exist_ok=True)
        os.makedirs("outputs", exist_ok=True)

        results = []
        cleaned_jd = clean_text(job_description)

        with st.spinner("Analyzing resumes using AI/NLP matching..."):
            for uploaded_file in uploaded_files:
                file_path = os.path.join("temp", uploaded_file.name)

                with open(file_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())

                resume_text = extract_text(file_path)
                cleaned_resume = clean_text(resume_text)

                score = calculate_similarity(cleaned_jd, cleaned_resume)
                skills = extract_skills(cleaned_resume)
                decision = get_decision(score)

                results.append({
                    "Resume File": uploaded_file.name,
                    "Score": score,
                    "Matched Skills": ", ".join(skills),
                    "Decision": decision
                })

        df = pd.DataFrame(results).sort_values(by="Score", ascending=False)
        df.to_csv("outputs/resume_screening_report.csv", index=False)

        st.markdown("""
        <div class="success-box">
            ✅ Resume screening completed successfully! Candidate ranking report is ready.
        </div>
        """, unsafe_allow_html=True)

        st.write("")

        total_resumes = len(df)
        shortlisted = len(df[df["Decision"] == "Shortlisted"])
        review = len(df[df["Decision"] == "Review Manually"])
        rejected = len(df[df["Decision"] == "Rejected"])

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            st.markdown(f"""
            <div class="metric-card">
                <h3>📄 Total Resumes</h3>
                <h2>{total_resumes}</h2>
            </div>
            """, unsafe_allow_html=True)

        with c2:
            st.markdown(f"""
            <div class="metric-card">
                <h3>✅ Shortlisted</h3>
                <h2>{shortlisted}</h2>
            </div>
            """, unsafe_allow_html=True)

        with c3:
            st.markdown(f"""
            <div class="metric-card">
                <h3>🧐 Manual Review</h3>
                <h2>{review}</h2>
            </div>
            """, unsafe_allow_html=True)

        with c4:
            st.markdown(f"""
            <div class="metric-card">
                <h3>❌ Rejected</h3>
                <h2>{rejected}</h2>
            </div>
            """, unsafe_allow_html=True)

        st.write("")
        st.markdown('<div class="section-title">🏆 Candidate Ranking Table</div>', unsafe_allow_html=True)

        def color_decision(value):
            if value == "Shortlisted":
                return "background-color: #dcfce7; color: #166534; font-weight: bold;"
            elif value == "Review Manually":
                return "background-color: #fef9c3; color: #854d0e; font-weight: bold;"
            else:
                return "background-color: #fee2e2; color: #991b1b; font-weight: bold;"

        styled_df = df.style.applymap(color_decision, subset=["Decision"])
        st.dataframe(styled_df, use_container_width=True)

        st.write("")
        st.markdown('<div class="section-title">📊 Resume Score Visualization</div>', unsafe_allow_html=True)
        st.bar_chart(df.set_index("Resume File")["Score"])

        st.write("")
        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇️ Download Screening Report CSV",
            data=csv,
            file_name="resume_screening_report.csv",
            mime="text/csv",
            use_container_width=True
        )

        st.markdown("""
        <div class="footer">
            Built as an AI/NLP HR Tech Portfolio Project using Python, Streamlit, Scikit-learn, Pandas, and Resume Parsing.
        </div>
        """, unsafe_allow_html=True)