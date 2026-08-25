import streamlit as st
import fitz  # PyMuPDF
from docx import Document

from job_matcher import skill_match
from ai_matcher import semantic_match
from candidate_score import extract_experience, calculate_score
from genai_analyzer import generate_ai_analysis

# ---------- Functions ----------

def extract_pdf(file):
    text = ""
    pdf = fitz.open(stream=file.read(), filetype="pdf")
    for page in pdf:
        text += page.get_text()
    return text

def extract_docx(file):
    doc = Document(file)
    return "\n".join([p.text for p in doc.paragraphs])

# ---------- UI ----------

st.set_page_config(page_title="Smart Resume Screening", layout="wide")

st.title("📄 Smart Resume Screening & Job Matching System")

st.write("Upload a resume and paste the job description.")

resume = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

jd = st.text_area("Paste Job Description", height=220)

if st.button("Analyze Candidate"):

    if resume is None or jd.strip() == "":
        st.warning("Please upload a resume and enter a Job Description.")
        st.stop()

    # Resume Extraction
    if resume.name.endswith(".pdf"):
        resume_text = extract_pdf(resume)
    else:
        resume_text = extract_docx(resume)

    # Skill Matching
    skill_result = skill_match(resume_text, jd)

    # Semantic Score
    semantic_score = semantic_match(resume_text, jd)

    # Experience
    experience = extract_experience(resume_text)

    # Final Score
    final_score, exp_score = calculate_score(
        skill_result["score"],
        semantic_score,
        experience
    )

    # ---------- Results ----------

    st.header("📊 Matching Results")

    col1, col2, col3 = st.columns(3)

    col1.metric("Skill Match", f'{skill_result["score"]}%')
    col2.metric("Semantic Match", f"{semantic_score}%")
    col3.metric("Final Score", f"{final_score}/100")

    st.subheader("✅ Matched Skills")
    st.write(skill_result["matched"])

    st.subheader("❌ Missing Skills")
    st.write(skill_result["missing"])

    st.subheader("💼 Experience")
    st.write(f"{experience} Years")

    st.divider()

    st.subheader("🤖 AI Recruiter Analysis")

    with st.spinner("Generating AI response..."):
        try:
            analysis = generate_ai_analysis(
                resume_text,
                jd,
                final_score
            )
            st.write(analysis)

        except Exception as e:
            st.error("Groq API not connected.")
            st.code(str(e))