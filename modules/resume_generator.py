from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_resume(name, skills, education, experience):

    prompt = f"""
    Create a professional resume.

    Name: {name}
    Skills: {skills}
    Education: {education}
    Experience: {experience}

    Format with sections:
    Summary
    Skills
    Education
    Experience
    """

    completion = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return completion.choices[0].message.content