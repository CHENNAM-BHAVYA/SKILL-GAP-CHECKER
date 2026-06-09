import re
import streamlit as st

import docx2txt
import PyPDF2

from job_requirements import JOB_ROLES, SKILL_KEYWORDS, LEARNING_RECOMMENDATIONS


def extract_text_from_resume(uploaded_file):
    file_type = uploaded_file.name.lower()
    if file_type.endswith(".pdf"):
        reader = PyPDF2.PdfReader(uploaded_file)
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
        return text
    if file_type.endswith(".docx"):
        content = docx2txt.process(uploaded_file)
        return content
    return ""


def normalize_text(text):
    return re.sub(r"[^A-Za-z0-9+/., ]+", " ", text).lower()


def extract_skills_from_text(text):
    normalized = normalize_text(text)
    skills_found = set()
    for skill in SKILL_KEYWORDS:
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"
        if re.search(pattern, normalized):
            skills_found.add(skill)
    return sorted(skills_found)


def compare_skills(user_skills, required_skills):
    matched = [skill for skill in required_skills if skill in user_skills]
    missing = [skill for skill in required_skills if skill not in user_skills]
    score = 0
    if required_skills:
        score = int(len(matched) / len(required_skills) * 100)
    return matched, missing, score


def build_report(role, user_skills, matched, missing, score, recommendations):
    lines = [
        f"Role: {role}",
        f"Skill Match Score: {score}%",
        "",
        "Detected Resume Skills:",
        *[f"- {skill}" for skill in user_skills],
        "",
        "Matched Required Skills:",
        *[f"- {skill}" for skill in matched],
        "",
        "Missing Skills:",
        *[f"- {skill}" for skill in missing],
        "",
        "Recommended Learning Resources:",
        *[f"- {rec}" for rec in recommendations],
    ]
    return "\n".join(lines)


def render_style():
    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(135deg, #eef2ff 0%, #ffffff 100%);
        }
        .title {
            font-size: 2.4rem;
            font-weight: 700;
        }
        .section-box {
            padding: 1.5rem;
            border-radius: 18px;
            background: #ffffff;
            box-shadow: 0 16px 40px rgba(15, 23, 42, 0.08);
            border: 1px solid rgba(203, 213, 225, 0.45);
        }
        .metric-card {
            padding: 1.25rem;
            border-radius: 16px;
            background: linear-gradient(135deg, #eef2ff 0%, #ffffff 100%);
            border: 1px solid rgba(59, 130, 246, 0.15);
        }
        .summary-text {
            color: #475569;
            font-size: 1rem;
            line-height: 1.7;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def main():
    st.set_page_config(page_title="AI Skill Gap Analyzer", layout="wide")
    render_style()

    st.markdown("<div class='title'>AI-Based Skill Gap Analyzer and Career Recommendation System</div>", unsafe_allow_html=True)
    st.markdown(
        "<p class='summary-text'>Upload your resume, select a target role, and get a clear visual breakdown of your current skills, missing qualifications, and learning recommendations.</p>",
        unsafe_allow_html=True,
    )

    with st.sidebar:
        st.markdown("### 🚀 Start Your Career Journey")
        selected_role = st.selectbox("Choose target role", list(JOB_ROLES.keys()))
        show_details = st.checkbox("Show job role requirements", value=False)
        st.markdown("---")
        st.markdown("### How it works")
        st.markdown(
            "1. Upload resume\n2. Extract skills automatically\n3. Compare against role requirements\n4. Review gaps and recommendations"
        )
        st.markdown("---")
        st.markdown("### Supported Features")
        st.write(
            "- Resume upload\n- Skill extraction\n- Role-based comparison\n- Gap detection\n- Match scoring\n- Learning resources"
        )

    uploaded_file = st.file_uploader("Upload your resume (PDF or DOCX)", type=["pdf", "docx"])

    if uploaded_file:
        raw_text = extract_text_from_resume(uploaded_file)
        if not raw_text.strip():
            st.warning("Could not extract text from the uploaded file. Please try another resume.")
            return

        user_skills = extract_skills_from_text(raw_text)
        required_skills = JOB_ROLES[selected_role]
        matched, missing, score = compare_skills(user_skills, required_skills)

        st.markdown("<div class='section-box'>", unsafe_allow_html=True)
        st.subheader(f"Role: {selected_role}")

        top1, top2 = st.columns([2, 1])
        with top1:
            st.markdown("#### Skill Match Overview")
            st.progress(score / 100)
            st.metric("Match Score", f"{score}%", delta=f"{len(matched)}/{len(required_skills)} skills")
            if score >= 80:
                st.success("Excellent alignment! Your resume is very close to the role requirements.")
            elif score >= 50:
                st.info("Good progress — focus on the missing skills below.")
            else:
                st.warning("There is a larger gap. Use the recommendations to strengthen your profile.")

        with top2:
            st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
            st.metric("Detected Skills", len(user_skills))
            st.metric("Required Skills", len(required_skills))
            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='section-box'>", unsafe_allow_html=True)
        left, right = st.columns(2)

        with left:
            st.subheader("Detected Skills")
            if user_skills:
                st.write(", ".join(user_skills))
            else:
                st.info("No recognized skills were extracted from your resume.")

            st.subheader("Matched Skills")
            if matched:
                st.write(", ".join(matched))
            else:
                st.warning("No matched skills were detected for this target role.")

        with right:
            st.subheader("Missing Skills")
            if missing:
                st.write(", ".join(missing))
            else:
                st.success("No missing skills—your resume meets the role expectations!")

            st.subheader("Learning Recommendations")
            recommendations = []
            for skill in missing:
                recommendations.extend(LEARNING_RECOMMENDATIONS.get(skill, []))
            if not recommendations:
                recommendations = LEARNING_RECOMMENDATIONS.get(selected_role, [
                    "Review the role's required skills and add relevant examples to your resume.",
                ])
            for rec in recommendations[:8]:
                st.write(f"• {rec}")

        st.markdown("</div>", unsafe_allow_html=True)

        if show_details:
            st.markdown("<div class='section-box'>", unsafe_allow_html=True)
            st.subheader("Required Skills for Selected Role")
            st.write(", ".join(required_skills))
            st.markdown("</div>", unsafe_allow_html=True)

        report_text = build_report(selected_role, user_skills, matched, missing, score, recommendations)
        st.download_button(
            label="Download Analysis Report",
            data=report_text,
            file_name="skill_gap_report.txt",
            mime="text/plain",
        )
    else:
        st.info("Upload a resume document to start the skill gap analysis.")


if __name__ == "__main__":
    main()
