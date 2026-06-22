import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os
st.set_page_config(
    page_title="AI Career Advisor",
    page_icon="🚀"
)

load_dotenv()

genai.configure(
    api_key=os.getenv("GOOGLE_API_KEY")
)

st.title("AI Career Advisor")

skills = st.text_area("Enter Skills")

interests = st.text_area("Enter Interests")

education = st.text_input("Education")

if st.button("Get Career Advice"):
    if not skills or not interests or not education:
        st.warning("Please fill all fields.")

    else:
        model = genai.GenerativeModel("gemini-2.5-flash")
        prompt = f"""
        Suggest suitable careers for a person with:

        Skills: {skills}
        Interests: {interests}
        Education: {education}

        Also provide:
        1. Career recommendations
        2. Required skills
        3. Learning resources
        4. Future opportunities
        """
        with st.spinner("Generating career advice..."):
         response =  model.generate_content(prompt)
         st.success("Career advice generated successfully!")
         st.header("🎯 Career Suggestions")
         report = response.text
         st.subheader("Career Advice")
         st.write(report)
         st.download_button(
            "📥 Download Report",
            report,
            file_name="career_report.txt"
            )

        
