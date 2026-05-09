import streamlit as st
from modules.resume_generator import generate_resume
from modules.cover_letter_generator import generate_cover_letter

st.title("AI Resume & Cover Letter Generator")

st.header("Enter Your Details")

name = st.text_input("Full Name")
skills = st.text_area("Skills")
education = st.text_area("Education")
experience = st.text_area("Experience")

role = st.text_input("Job Role")
company = st.text_input("Company Name")

col1, col2 = st.columns(2)

with col1:
    if st.button("Generate Resume"):

        resume = generate_resume(
            name,
            skills,
            education,
            experience
        )

        st.subheader("Generated Resume")
        st.write(resume)

with col2:
    if st.button("Generate Cover Letter"):

        cover_letter = generate_cover_letter(
            name,
            role,
            company,
            skills
        )

        st.subheader("Generated Cover Letter")
        st.write(cover_letter)