import streamlit as st
import re
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="AI Skill Gap Analyzer", page_icon="🎯", layout="wide")
st.title("🎯 AI-Powered Skill Gap Analyzer & Career Path Predictor")
st.caption("Upload a resume and compare its skills with target job roles.")

SKILL_BANK = [
    "python", "java", "c", "c++", "sql", "mysql", "html", "css", "javascript",
    "react", "node.js", "flask", "django", "streamlit", "machine learning",
    "deep learning", "nlp", "tensorflow", "pytorch", "scikit-learn", "pandas",
    "numpy", "opencv", "aws", "azure", "docker", "kubernetes", "linux",
    "git", "github", "terraform", "jenkins", "excel", "power bi", "tableau",
    "data analysis", "rest api", "mongodb", "communication", "problem solving"
]
ROLES = {
    "Python Developer": ["python", "sql", "git", "rest api", "flask", "django", "pandas"],
    "Data Analyst": ["python", "sql", "excel", "power bi", "tableau", "pandas", "numpy", "data analysis"],
    "Machine Learning Engineer": ["python", "machine learning", "deep learning", "scikit-learn", "pandas", "numpy", "tensorflow"],
    "AI / NLP Engineer": ["python", "nlp", "machine learning", "deep learning", "pytorch", "tensorflow", "sql"],
    "Cloud / DevOps Engineer": ["linux", "aws", "docker", "kubernetes", "terraform", "jenkins", "git", "python"]
}

def extract_text(upload):
    raw = upload.getvalue()
    if upload.name.lower().endswith(".pdf"):
        try:
            import PyPDF2
            reader = PyPDF2.PdfReader(upload)
            return "\n".join(page.extract_text() or "" for page in reader.pages)
        except Exception:
            st.error("Could not read this PDF. Try uploading a text-based PDF or TXT file.")
            return ""
    return raw.decode("utf-8", errors="ignore")

def find_skills(text):
    t = re.sub(r"\s+", " ", text.lower())
    found = []
    for skill in SKILL_BANK:
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
        if re.search(pattern, t):
            found.append(skill)
    return sorted(set(found))

upload = st.file_uploader("Upload your resume (PDF or TXT)", type=["pdf", "txt"])
target = st.selectbox("Choose a target career role", list(ROLES.keys()))
if upload:
    resume_text = extract_text(upload)
    if resume_text.strip():
        candidate_skills = find_skills(resume_text)
        required = ROLES[target]
        matched = [s for s in required if s in candidate_skills]
        missing = [s for s in required if s not in candidate_skills]
        score = round(len(matched) / len(required) * 100) if required else 0
        a, b, c = st.columns(3)
        a.metric("Role match", f"{score}%")
        b.metric("Matched skills", len(matched))
        c.metric("Skills to develop", len(missing))
        st.subheader("Skills detected in your resume")
        st.write(", ".join(candidate_skills) if candidate_skills else "No supported skills detected.")
        left, right = st.columns(2)
        with left:
            st.success("Matched skills")
            st.write(", ".join(matched) if matched else "No matches yet.")
        with right:
            st.warning("Skill gaps")
            st.write(", ".join(missing) if missing else "Great! No gaps in this role's checklist.")
        st.subheader("Suggested learning plan")
        for i, skill in enumerate(missing, 1):
            st.write(f"{i}. Learn **{skill}** — study the fundamentals, complete a small project, and add evidence to your portfolio.")
        st.info("This is a keyword-based prototype. Review the extracted skills manually; it does not make hiring decisions.")
else:
    st.write("Upload a resume to see extracted skills, role matching, and a personalized learning checklist.")
    st.subheader("Available career paths")
    for role, skills in ROLES.items():
        with st.expander(role):
            st.write(", ".join(skills))
