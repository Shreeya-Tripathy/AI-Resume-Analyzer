import streamlit as st
import pdfplumber

# ---- Functions ----
def extract_text_from_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                text += page.extract_text()
    return text.lower()

skills_db = ["python","java","c++","machine learning","sql","html","css"]

def analyze_resume(text):
    return [skill for skill in skills_db if skill in text]

def calculate_score(skills):
    return round((len(skills)/len(skills_db))*100,2)

# ---- UI ----
st.title("📄 AI Resume Analyzer")

file = st.file_uploader("Upload Resume", type="pdf")

if file:
    text = extract_text_from_pdf(file)
    skills = analyze_resume(text)
    score = calculate_score(skills)

    st.subheader("✅ Skills Found")
    st.write(skills)

    st.subheader("📊 Score")
    st.progress(int(score))
    st.write(f"{score}%")