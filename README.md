# AI-Based Skill Gap Analyzer and Career Recommendation System

A Streamlit web app to analyze resumes, detect skills, compare them against job role requirements, calculate a skill match score, and recommend learning resources.

## Features

- Resume upload (PDF and DOCX)
- Automatic skill extraction
- Job role selection
- Skill gap detection
- Match score calculation
- Learning recommendations
- Downloadable analysis report

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   streamlit run app.py
   ```

## Supported Roles

- Data Analyst
- Data Scientist
- ML Engineer
- Software Developer
- Java Developer
- Full Stack Developer

## Notes

- Resume files are not permanently stored by the application.
- The current skill extraction uses a keyword-based approach and can be extended with NLP libraries for higher accuracy.
