import streamlit as st
import pandas as pd
from resume_parser import extract_resume_text
from analyzer import analyze_resume

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

st.title("📄 AI Resume Analyzer")
st.write("Upload your resume to get an AI-driven skill match score and feedback.")


uploaded_file = st.file_uploader("Upload your resume (PDF or DOCX)", type=["pdf", "docx"])


job_description = st.text_area(
    "Paste a job description (optional) to check role-fit match:",
    height=150
)

if uploaded_file is not None:
    with st.spinner("Analyzing resume..."):
        resume_text = extract_resume_text(uploaded_file)
        results = analyze_resume(resume_text, job_description)

    st.success("Analysis complete!")


    
    st.subheader("Overall Skill Match Score")
    st.metric(label="Score", value=f"{results['overall_score']}%")
    st.progress(results['overall_score'] / 100)

   
    if results["tfidf_match_score"] is not None:
        st.subheader("Job Description Match (NLP-based)")
        col1, col2 = st.columns(2)
        with col1:
            st.metric(label="TF-IDF Similarity", value=f"{results['tfidf_match_score']}%")
            st.caption("Keyword-weighted match based on word importance")
        with col2:
            st.metric(label="spaCy Semantic Similarity", value=f"{results['spacy_match_score']}%")
            st.caption("Meaning-based match using word vectors")

    
    st.subheader("Category Breakdown")
    for category, data in results["categories"].items():
        with st.expander(f"{category} — {data['score']}%"):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("✅ **Matched Skills**")
                st.write(", ".join(data["matched"]) if data["matched"] else "None found")
            with col2:
                st.markdown("❌ **Missing Skills**")
                st.write(", ".join(data["missing"]) if data["missing"] else "None — great job!")

    
    st.subheader("Summary Table")
    summary_rows = [
        {"Category": cat, "Score (%)": data["score"],
         "Matched": len(data["matched"]), "Missing": len(data["missing"])}
        for cat, data in results["categories"].items()
    ]
    df = pd.DataFrame(summary_rows)
    st.dataframe(df, use_container_width=True)
else:
    st.info("👆 Upload a resume to get started.")