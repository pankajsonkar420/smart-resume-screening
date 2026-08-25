import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

def generate_ai_analysis(resume_text, jd_text, score):

    client = Groq(
        api_key=os.getenv("GROQ_API_KEY")
    )

    prompt = f"""
    You are an HR recruiter.

    Resume:
    {resume_text}

    Job Description:
    {jd_text}

    Candidate Score: {score}/100

    Give:
    1. Profile Summary
    2. Strengths
    3. Missing Skills
    4. Hiring Recommendation
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.4
    )

    return response.choices[0].message.content