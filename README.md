# AI-Powered Skill Gap Analyzer & Career Path Predictor

## Features
- Upload a PDF or TXT resume.
- Extract skills using NLP-style text preprocessing and skill dictionary matching.
- Compare skills against five target job profiles.
- Show role-match percentage, matched skills, gaps, and a learning checklist.

## Run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Project structure
- `app.py` — Streamlit interface and skill-matching pipeline.
- `requirements.txt` — Python dependencies.

## Notes
This is a working educational prototype using transparent keyword extraction and role skill profiles. It is not a hiring decision system. Extend `SKILL_BANK` and `ROLES` with verified skills and job descriptions for a larger deployment.
