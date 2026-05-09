import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('GOOGLE_API_KEY')
if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in environment variables")

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-pro")


def generate_cover_letter(name, role, company, skills):

    prompt = f"""
    Write a professional cover letter.

    Candidate Name: {name}
    Applying for Role: {role}
    Company Name: {company}
    Skills: {skills}

    The letter should be professional and suitable for a fresher.
    """

    response = model.generate_content(prompt)

    return response.text